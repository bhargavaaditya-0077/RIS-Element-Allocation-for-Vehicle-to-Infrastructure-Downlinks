"""Core of the RIS V2I downlink environment, vectorised over parallel drops on the GPU.

RIS geometry (64 x 64 elements in 128 tiles), user drops and mobility, the frame loop in which the tiles are assigned
one after another (action mask, coverage guard), received signal and rates, and the reference rules round robin,
random and greedy. The complete environment of the paper is environment.ris_v2i_env.RISEnv; the modules
core -> propagation -> link_budget -> reliability -> tracking -> reconfiguration -> ris_v2i_env each add one part
of the model of Sections 2 and 3.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, asdict
from typing import Any, Callable, Dict, Optional, Tuple

import numpy as np
import torch
import torch.nn.functional as F
from scipy.special import j0

C_LIGHT = 299_792_458.0
N_USER_FEATS = 6
N_GLOBAL_FEATS = 2


@dataclass
class CoreConfig:
    M_rows: int = 64
    M_cols: int = 64
    N: int = 30
    beta: float = 0.9
    tx_power_dbm: float = 30.0
    phase_bits: int = 3
    carrier_freq_ghz: float = 3.5
    bandwidth_mhz: float = 20.0
    noise_figure_db: float = 9.0
    frame_ms: float = 10.0
    max_distance_m: float = 100.0
    min_distance_m: float = 10.0
    az_max_deg: float = 80.0
    ris_height_m: float = 6.0
    user_height_m: float = 1.5
    path_loss_exp: float = 2.0
    k_factor_db: float = 10.0
    speed_kmh_min: float = 2.0
    speed_kmh_max: float = 120.0
    redrop_every: int = 10
    chunk_size: int = 32
    include_cancellation: bool = True
    coverage_guard: bool = True
    min_chunks_per_user: int = 1
    edge_features: bool = True
    w_sum_rate: float = 1.0
    w_jfi: float = 20.0
    jfi_floor: float = 0.55
    w_jfi_penalty: float = 100.0
    w_coverage: float = 2.0
    r_min: float = 0.5
    reward_scale: float = 0.1

    @property
    def M(self) -> int:
        return self.M_rows * self.M_cols

    @property
    def n_chunks(self) -> int:
        return self.M // self.chunk_size

    @classmethod
    def from_yaml(cls, cfg: Dict[str, Any]) -> "CoreConfig":
        s, n, g = cfg["system"], cfg["nr5g"], cfg["geometry"]
        m, e, r = cfg["mobility"], cfg["env"], cfg["reward"]
        return cls(
            M_rows=int(s["M_rows"]), M_cols=int(s["M_cols"]), N=int(s["N"]),
            beta=float(s["beta"]), tx_power_dbm=float(s["tx_power_dbm"]),
            phase_bits=int(s["phase_bits"]),
            carrier_freq_ghz=float(n["carrier_freq_ghz"]),
            bandwidth_mhz=float(n["bandwidth_mhz"]),
            noise_figure_db=float(n["noise_figure_db"]),
            frame_ms=float(n["frame_ms"]),
            max_distance_m=float(g["max_distance_m"]),
            min_distance_m=float(g["min_distance_m"]),
            az_max_deg=float(g["az_max_deg"]),
            ris_height_m=float(g["ris_height_m"]),
            user_height_m=float(g["user_height_m"]),
            path_loss_exp=float(g["path_loss_exp"]),
            k_factor_db=float(g["k_factor_db"]),
            speed_kmh_min=float(m["speed_kmh_min"]),
            speed_kmh_max=float(m["speed_kmh_max"]),
            redrop_every=int(m["redrop_every"]),
            chunk_size=int(e["chunk_size"]),
            include_cancellation=bool(e["include_cancellation"]),
            coverage_guard=bool(e.get("coverage_guard", False)),
            min_chunks_per_user=int(e.get("min_chunks_per_user", 1)),
            edge_features=bool(e.get("edge_features", False)),
            w_sum_rate=float(r["w_sum_rate"]), w_jfi=float(r["w_jfi"]),
            jfi_floor=float(r.get("jfi_floor", 0.0)),
            w_jfi_penalty=float(r.get("w_jfi_penalty", 0.0)),
            w_coverage=float(r.get("w_coverage", 0.0)),
            r_min=float(r.get("r_min", 0.5)),
            reward_scale=float(r["scale"]),
        )

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


class RISEnv:
    def __init__(self, cfg: CoreConfig, num_envs: int,
                 device: str | torch.device = "cuda", seed: int = 0):
        if cfg.M % cfg.chunk_size != 0:
            raise ValueError("M must be divisible by chunk_size")
        if cfg.coverage_guard and cfg.min_chunks_per_user * cfg.N > cfg.n_chunks:
            raise ValueError("min_chunks_per_user * N exceeds the number of chunks")
        if str(device) == "cuda" and not torch.cuda.is_available():
            device = "cpu"
        self.cfg = cfg
        self.device = torch.device(device)
        self.B, self.N, self.M = int(num_envs), cfg.N, cfg.M
        self.J, self.C = cfg.n_chunks, cfg.chunk_size
        self.action_dim = self.N + 1 if cfg.include_cancellation else self.N
        self.base_dim = self.N * N_USER_FEATS + N_GLOBAL_FEATS
        self.state_dim = self.base_dim + (self.N * self.N if cfg.edge_features else 0)

        self.rng = np.random.default_rng(seed)
        self.gen = torch.Generator(device=self.device)
        self.gen.manual_seed(int(seed))

        self.wavelength = C_LIGHT / (cfg.carrier_freq_ghz * 1e9)
        self.noise_dbm = (-174.0 + 10.0 * math.log10(cfg.bandwidth_mhz * 1e6)
                          + cfg.noise_figure_db)
        self.snr_tx_lin = 10.0 ** ((cfg.tx_power_dbm - self.noise_dbm) / 10.0)
        self.pl0_db = 20.0 * math.log10(4.0 * math.pi / self.wavelength)
        self.k_lin = 10.0 ** (cfg.k_factor_db / 10.0)
        self.los_amp = math.sqrt(self.k_lin / (self.k_lin + 1.0))
        self.nlos_std = math.sqrt(1.0 / (self.k_lin + 1.0))
        self.az_max = math.radians(cfg.az_max_deg)
        self.q_step = 2.0 * math.pi / (2 ** cfg.phase_bits)

        rows = torch.arange(cfg.M_rows, dtype=torch.float32).repeat_interleave(cfg.M_cols)
        cols = torch.arange(cfg.M_cols, dtype=torch.float32).repeat(cfg.M_rows)
        self._rows = rows.to(self.device).view(1, 1, -1)
        self._cols = cols.to(self.device).view(1, 1, -1)
        self._ar = torch.arange(self.N, device=self.device)

        self._frames_since_drop: Optional[int] = None
        self.t = 0

    def _t(self, x: np.ndarray) -> torch.Tensor:
        return torch.as_tensor(x, dtype=torch.float32, device=self.device)

    def _crandn(self, shape) -> torch.Tensor:
        re = torch.randn(shape, generator=self.gen, device=self.device)
        im = torch.randn(shape, generator=self.gen, device=self.device)
        return torch.complex(re, im) * math.sqrt(0.5)

    def path_loss_db(self, d: np.ndarray) -> np.ndarray:
        return self.pl0_db + 10.0 * self.cfg.path_loss_exp * np.log10(d)

    def _sample_xy(self, shape) -> Tuple[np.ndarray, np.ndarray]:
        c = self.cfg
        r = np.sqrt(self.rng.uniform(c.min_distance_m ** 2, c.max_distance_m ** 2, shape))
        az = self.rng.uniform(-self.az_max, self.az_max, shape)
        return r * np.sin(az), r * np.cos(az)

    def _drop(self) -> None:
        B, N, M, c = self.B, self.N, self.M, self.cfg
        self.ut_x, self.ut_y = self._sample_xy((B, N))
        self.ur_x, self.ur_y = self._sample_xy((B, N))
        self.speed_kmh = self.rng.uniform(c.speed_kmh_min, c.speed_kmh_max, (B, N))
        self.speed_ms = self.speed_kmh / 3.6
        self.heading = self.rng.uniform(0.0, 2.0 * math.pi, (B, N))
        self.doppler_hz = self.speed_ms / self.wavelength
        rho = j0(2.0 * math.pi * self.doppler_hz * c.frame_ms * 1e-3)
        self.rho = rho
        self._rho_t = self._t(rho).unsqueeze(-1)
        self._rho_c = self._t(np.sqrt(np.clip(1.0 - rho ** 2, 0.0, 1.0))).unsqueeze(-1)
        self.h_nlos = self._crandn((B, N, M)) * self.nlos_std
        self.g_nlos = self._crandn((B, N, M)) * self.nlos_std
        self._frames_since_drop = 0

    def _move(self) -> None:
        c = self.cfg
        T = c.frame_ms * 1e-3
        nx = self.ur_x + self.speed_ms * T * np.sin(self.heading)
        ny = self.ur_y + self.speed_ms * T * np.cos(self.heading)
        r = np.hypot(nx, ny)
        az = np.arctan2(nx, ny)
        bad = (r > c.max_distance_m) | (r < c.min_distance_m) | (np.abs(az) > self.az_max)
        self.heading = np.where(bad, (self.heading + math.pi) % (2.0 * math.pi), self.heading)
        self.ur_x = np.where(bad, self.ur_x, nx)
        self.ur_y = np.where(bad, self.ur_y, ny)
        w = self._crandn(self.g_nlos.shape) * self.nlos_std
        self.g_nlos = self._rho_t * self.g_nlos + self._rho_c * w

    def _los(self, x: np.ndarray, y: np.ndarray) -> Tuple[torch.Tensor, np.ndarray]:
        c = self.cfg
        r_h = np.hypot(x, y)
        dz = c.user_height_m - c.ris_height_m
        d = np.sqrt(r_h ** 2 + dz ** 2)
        az = np.arctan2(x, y)
        el = np.arctan2(dz, r_h)
        u = self._t(np.sin(az) * np.cos(el)).unsqueeze(-1)
        v = self._t(np.sin(el)).unsqueeze(-1)
        ph0 = self._t(np.mod(2.0 * math.pi * d / self.wavelength, 2.0 * math.pi)).unsqueeze(-1)
        phase = math.pi * (self._cols * u + self._rows * v) - ph0
        los = torch.polar(torch.full_like(phase, self.los_amp), phase)
        return los, d

    @torch.no_grad()
    def new_frame(self) -> None:
        """Advance one 10 ms frame (users move, fading ages) or re-drop users."""
        if self._frames_since_drop is None or self._frames_since_drop >= self.cfg.redrop_every:
            self._drop()
        else:
            self._move()
        self._frames_since_drop += 1
        self._build_channels()

    @torch.no_grad()
    def _build_channels(self) -> None:
        B, N, J, C = self.B, self.N, self.J, self.C
        los_h, d_ut = self._los(self.ut_x, self.ut_y)
        los_g, d_ur = self._los(self.ur_x, self.ur_y)
        self.d_ut, self.d_ur = d_ut, d_ur
        amp_h = np.sqrt(self.snr_tx_lin * 10.0 ** (-self.path_loss_db(d_ut) / 10.0))
        amp_g = self.cfg.beta * np.sqrt(10.0 ** (-self.path_loss_db(d_ur) / 10.0))
        h = self._t(amp_h).unsqueeze(-1) * (los_h + self.h_nlos)
        g = self._t(amp_g).unsqueeze(-1) * (los_g + self.g_nlos)
        del los_h, los_g

        phi = torch.angle(h * g).neg_()
        phi_q = torch.round(phi / self.q_step) * self.q_step
        w = h * torch.polar(torch.ones_like(phi_q), phi_q)
        del phi, phi_q, h
        self.g, self.w = g, w

        gp = g.view(B, N, J, C).permute(0, 2, 1, 3)
        wp = w.view(B, N, J, C).permute(0, 2, 3, 1)
        self.delta = torch.matmul(gp, wp)

        P = self.delta.real ** 2 + self.delta.imag ** 2
        self.edge = torch.log1p(P) / 5.0
        own = P.diagonal(dim1=2, dim2=3)
        self.leak = P.sum(dim=2) - own
        amp = own.sqrt()
        self.rel_gain = amp / amp.mean(dim=1, keepdim=True).clamp_min(1e-12) - 1.0
        full = self.delta.diagonal(dim1=2, dim2=3).sum(dim=1)
        full_db = 10.0 * torch.log10(full.real ** 2 + full.imag ** 2 + 1e-12)
        self.ls_feat = (full_db - 40.0) / 15.0
        self.full_snr_db = full_db

    @torch.no_grad()
    def reset_episode(self) -> torch.Tensor:
        B, N, d = self.B, self.N, self.device
        self.t = 0
        self.S = torch.zeros(B, N, N, dtype=torch.complex64, device=d)
        self.L = torch.zeros(B, N, device=d)
        self.n_cancel = torch.zeros(B, device=d)
        self.rate = torch.zeros(B, N, device=d)
        self.interf = torch.zeros(B, N, device=d)
        self.sum_rate = torch.zeros(B, device=d)
        self.jfi = torch.zeros(B, device=d)
        self.U = torch.full((B,), -self.cfg.w_jfi_penalty * self.cfg.jfi_floor, device=d)
        self.actions = torch.full((B, self.J), -1, dtype=torch.long, device=d)
        return self._obs()

    def _metrics_S(self, S: torch.Tensor):
        """Rates from the complex received matrix S[b,i,k]."""
        return self._metrics(S.real ** 2 + S.imag ** 2)

    def _metrics(self, P: torch.Tensor):
        sig = P.diagonal(dim1=-2, dim2=-1)
        interf = (P.sum(-1) - sig).clamp_min(0.0)
        rate = torch.log2(1.0 + sig / (interf + 1.0))
        return rate, interf

    def _utility(self, rate: torch.Tensor):
        c = self.cfg
        sr = rate.sum(-1)
        jfi = sr ** 2 / (self.N * (rate ** 2).sum(-1)).clamp_min(1e-12)
        jfi = torch.where(sr > 1e-9, jfi, torch.zeros_like(jfi))
        U = (c.w_sum_rate * sr + c.w_jfi * jfi
             - c.w_jfi_penalty * (c.jfi_floor - jfi).clamp_min(0.0))
        if c.w_coverage > 0.0:
            U = U + c.w_coverage * (rate.clamp(max=c.r_min) / c.r_min).sum(-1)
        return sr, jfi, U

    @torch.no_grad()
    def action_mask(self) -> torch.Tensor:
        """(B, A) bool. With coverage_guard: once the remaining chunks equal the
        outstanding per-user minimum, only users still below it are valid."""
        B, N = self.B, self.N
        mask = torch.ones(B, self.action_dim, dtype=torch.bool, device=self.device)
        if not self.cfg.coverage_guard or self.t >= self.J:
            return mask
        deficit = (self.cfg.min_chunks_per_user - self.L).clamp_min(0.0)
        forced = deficit.sum(1) >= (self.J - self.t)
        mask[:, :N] = torch.where(forced.unsqueeze(1), deficit > 0, mask[:, :N])
        if self.cfg.include_cancellation:
            mask[:, N] = ~forced
        return mask

    @torch.no_grad()
    def step(self, action: torch.Tensor):
        N = self.N
        a = action.long()
        is_user = a < N
        k = a.clamp(max=N - 1)
        onehot = F.one_hot(k, N).float() * is_user.unsqueeze(1).float()
        D = self.delta[:, self.t]
        col = (D * onehot.unsqueeze(1)).sum(-1)
        self.S = self.S + col.unsqueeze(2) * onehot.unsqueeze(1)
        self.L += onehot
        self.n_cancel += (~is_user).float()
        self.actions[:, self.t] = a

        self.rate, self.interf = self._metrics_S(self.S)
        self.sum_rate, self.jfi, U = self._utility(self.rate)
        reward = (U - self.U) * self.cfg.reward_scale
        self.U = U
        self.t += 1
        done = self.t >= self.J
        return self._obs(), reward, done, {"sum_rate": self.sum_rate, "jfi": self.jfi}

    def _obs(self) -> torch.Tensor:
        B, N, J = self.B, self.N, self.J
        live = self.t < J
        z = torch.zeros(B, N, device=self.device)
        rel = self.rel_gain[:, self.t] if live else z
        leak = torch.log1p(self.leak[:, self.t]) / 5.0 if live else z
        u = torch.stack([self.rate / 5.0, self.L * (N / J), self.ls_feat, rel,
                         torch.log1p(self.interf) / 5.0, leak], dim=-1)
        g = torch.stack([torch.full((B,), self.t / J, device=self.device),
                         self.n_cancel / J], dim=-1)
        parts = [u.reshape(B, -1), g]
        if self.cfg.edge_features:
            e = self.edge[:, self.t] if live else torch.zeros(B, N, N, device=self.device)
            parts.append(e.reshape(B, -1))
        return torch.cat(parts, dim=1)

    @torch.no_grad()
    def greedy_action(self) -> torch.Tensor:
        """One-step-lookahead oracle on the same utility, respecting the mask."""
        B, N = self.B, self.N
        D = self.delta[:, self.t]
        P = self.S.real ** 2 + self.S.imag ** 2
        newS = self.S + D
        Pn = newS.real ** 2 + newS.imag ** 2
        tot = P.sum(-1).unsqueeze(1) - P.transpose(1, 2) + Pn.transpose(1, 2)
        sig = P.diagonal(dim1=1, dim2=2).unsqueeze(1).expand(B, N, N).clone()
        sig[:, self._ar, self._ar] = Pn.diagonal(dim1=1, dim2=2)
        interf = (tot - sig).clamp_min(0.0)
        rate = torch.log2(1.0 + sig / (interf + 1.0))
        _, _, Uc = self._utility(rate)
        if self.cfg.include_cancellation:
            Uc = torch.cat([Uc, self.U.unsqueeze(1)], dim=1)
        Uc = Uc.masked_fill(~self.action_mask(), float("-inf"))
        return Uc.argmax(dim=1)

    @torch.no_grad()
    def direct_rates(self) -> torch.Tensor:
        """Recompute rates from scratch over all M elements (correctness check)."""
        owner = self.actions.repeat_interleave(self.C, dim=1)
        mask = (owner.unsqueeze(1) == self._ar.view(1, -1, 1)).to(self.w.dtype)
        S = torch.einsum("bie,bke->bik", self.g, self.w * mask)
        return self._metrics_S(S)[0]

    def link_budget(self) -> Dict[str, float]:
        c = self.cfg
        vmin, vmax = c.speed_kmh_min / 3.6, c.speed_kmh_max / 3.6
        T = c.frame_ms * 1e-3
        return {
            "wavelength_m": self.wavelength,
            "noise_dbm": self.noise_dbm,
            "PL_10m_db": float(self.path_loss_db(np.array(10.0))),
            "PL_50m_db": float(self.path_loss_db(np.array(50.0))),
            "PL_100m_db": float(self.path_loss_db(np.array(100.0))),
            "doppler_min_hz": vmin / self.wavelength,
            "doppler_max_hz": vmax / self.wavelength,
            "rho_at_min_speed": float(j0(2 * math.pi * vmin / self.wavelength * T)),
            "rho_at_max_speed": float(j0(2 * math.pi * vmax / self.wavelength * T)),
        }


Policy = Callable[[RISEnv, torch.Tensor], torch.Tensor]


@torch.no_grad()
def rollout(env: RISEnv, policy: Policy) -> Dict[str, float]:
    obs = env.reset_episode()
    done = False
    while not done:
        obs, _, done, _ = env.step(policy(env, obs))
    served = (env.L > 0).sum(1).float()
    covered = (env.rate >= env.cfg.r_min).sum(1).float()
    return {
        "sum_rate": env.sum_rate.mean().item(),
        "sum_rate_std": env.sum_rate.std().item() if env.B > 1 else 0.0,
        "jfi": env.jfi.mean().item(),
        "served_users": served.mean().item(),
        "covered_users": covered.mean().item(),
        "p5_user_rate": torch.quantile(env.rate.flatten(), 0.05).item(),
        "cancel_elems": (env.n_cancel * env.C).mean().item(),
        "min_user_rate": env.rate.min(1).values.mean().item(),
        "utility": env.U.mean().item(),
    }


def make_random_policy(seed: int = 0) -> Policy:
    g: Dict[str, torch.Generator] = {}

    def pol(env: RISEnv, obs: torch.Tensor) -> torch.Tensor:
        if "g" not in g:
            g["g"] = torch.Generator(device=env.device)
            g["g"].manual_seed(seed)
        m = env.action_mask().float()
        return torch.multinomial(m, 1, generator=g["g"]).squeeze(1)
    return pol


def round_robin_policy(env: RISEnv, obs: torch.Tensor) -> torch.Tensor:
    return torch.full((env.B,), env.t % env.N, dtype=torch.long, device=env.device)


def greedy_policy(env: RISEnv, obs: torch.Tensor) -> torch.Tensor:
    return env.greedy_action()


BASELINES: Dict[str, Policy] = {
    "random(N+1)": make_random_policy(0),
    "round_robin": round_robin_policy,
    "greedy_oracle": greedy_policy,
}
