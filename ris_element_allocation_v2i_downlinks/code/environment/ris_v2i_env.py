"""The environment of the paper: RISEnv and EnvConfig.

Scenario 3: one 3.5 GHz, 44 dBm gNB, element-level RIS path loss (Tang et al.) and OFDMA. Scenarios 1 and 2: the
shared-band pair model (one transmitter per user, path loss at the RIS centre). Also: position-only channel
knowledge, the greedy rule with a switching penalty kappa, Hungarian matching, and BASELINES (all reference
policies by name).
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any, Dict

import numpy as np
import torch
import torch.nn.functional as F

from environment.reconfiguration import (
    ALIGNMENTS, BASELINES, N_GLOBAL_FEATS, N_USER_FEATS, ReconfigurationConfig,
    RISEnv as _ReconfigurationEnv, coverage_greedy_policy, coverage_upper_bound,
    make_random_policy, rollout, rollout_window,
    sticky_cov_greedy_policy,
)


@dataclass
class EnvConfig(ReconfigurationConfig):
    channel_model: str = "tang"
    access: str = "ofdma"
    tower_dist_m: float = 80.0
    tower_az_deg: float = -40.0
    tower_height_m: float = 10.0
    tower_gain_dbi: float = 8.0
    ue_gain_dbi: float = 0.0
    elem_q: float = 3.0
    csi: str = "full"

    @classmethod
    def from_yaml(cls, cfg: Dict[str, Any]) -> "EnvConfig":
        base = ReconfigurationConfig.from_yaml(cfg).to_dict()
        p = cfg.get("physical", {})
        out = cls(**base,
                  csi=str(cfg.get("alignment", {}).get("csi", "full")),
                  channel_model=str(p.get("channel_model", "tang")),
                  access=str(p.get("access", "ofdma")),
                  tower_dist_m=float(p.get("tower_dist_m", 80.0)),
                  tower_az_deg=float(p.get("tower_az_deg", -40.0)),
                  tower_height_m=float(p.get("tower_height_m", 10.0)),
                  tower_gain_dbi=float(p.get("tower_gain_dbi", 8.0)),
                  ue_gain_dbi=float(p.get("ue_gain_dbi", 0.0)),
                  elem_q=float(p.get("elem_q", 3.0)))
        if out.channel_model not in ("tang", "pair"):
            raise ValueError("physical.channel_model must be tang | pair")
        if out.access not in ("ofdma", "same_resource"):
            raise ValueError("physical.access must be ofdma | same_resource")
        if out.csi not in ("full", "position"):
            raise ValueError("alignment.csi must be full | position")
        return out


class RISEnv(_ReconfigurationEnv):
    """The RIS V2I downlink of the paper (one gNB, element-level RIS path loss, OFDMA)."""

    def __init__(self, cfg: EnvConfig, num_envs: int,
                 device: str | torch.device = "cuda", seed: int = 0):
        super().__init__(cfg, num_envs, device, seed)
        self.cfg: EnvConfig = cfg
        lam = self.wavelength
        self.k0 = 2.0 * math.pi / lam
        dx = cfg.element_spacing_lambda * lam
        self.elem_gain = 2.0 * (cfg.elem_q + 1.0)
        gt = 10.0 ** (cfg.tower_gain_dbi / 10.0)
        gr = 10.0 ** (cfg.ue_gain_dbi / 10.0)
        self.Kt = gt * self.elem_gain * dx * dx / (4.0 * math.pi)
        self.Kr = gr * lam ** 2 / (16.0 * math.pi ** 2)
        az = math.radians(cfg.tower_az_deg)
        self.tower_xyz = (cfg.tower_dist_m * math.sin(az), cfg.tower_dist_m * math.cos(az),
                          cfg.tower_height_m - cfg.ris_height_m)
        self.h_tower = self._tower_hop()

    def _elem_dist(self, x, y, z):
        """(.., M) exact distance element -> point and cos of the angle to the RIS normal (+y)."""
        r = torch.sqrt((x - self._ex) ** 2 + y ** 2 + (z - self._ez) ** 2)
        return r, (y / r).clamp_min(0.0)

    def _tower_hop(self) -> torch.Tensor:
        xb, yb, zb = (torch.tensor(v, dtype=torch.float32, device=self.device) for v in self.tower_xyz)
        r, cs = self._elem_dist(xb, yb, zb)
        amp = math.sqrt(self.snr_tx_lin * self.Kt) * cs ** (self.cfg.elem_q / 2.0) / r
        return torch.polar(amp, torch.remainder(-self.k0 * r.double(), 2 * math.pi).float())

    def _user_hop(self, x: np.ndarray, y: np.ndarray):
        """Free-space Tang response RIS -> car (B,N,M) and its centre amplitude (B,N,1)."""
        dz = self.cfg.user_height_m - self.cfg.ris_height_m
        xt, yt = self._t(x).unsqueeze(-1), self._t(y).unsqueeze(-1)
        r, cs = self._elem_dist(xt, yt, torch.full_like(xt, dz))
        amp = math.sqrt(self.Kr) * cs ** (self.cfg.elem_q / 2.0) / r
        ph = torch.remainder(-self.k0 * r.double(), 2 * math.pi).float()
        return amp, ph

    def excess_loss_db(self, x: np.ndarray, y: np.ndarray, los: np.ndarray) -> np.ndarray:
        """38.901 UMi-SC path loss above free space (>= 0 dB) at the car."""
        c = self.cfg
        d2 = np.hypot(x, y)
        d3 = np.sqrt(d2 ** 2 + (c.ris_height_m - c.user_height_m) ** 2)
        fspl = 20.0 * np.log10(4.0 * math.pi * d3 / self.wavelength)
        return np.maximum(self.pl_db(d2, los) - fspl, 0.0)

    def _hops(self, rx_true, rx_hat, g_nlos_hat):
        h, g, g_hat = self._hops_full(rx_true, rx_hat, g_nlos_hat)
        if self.cfg.csi == "position" and self.cfg.alignment != "perfect":
            g_hat = self._g_position_only(rx_hat)
        return h, g, g_hat

    def _mean_gain_lin(self, x: np.ndarray, y: np.ndarray, db_fn) -> np.ndarray:
        """Large-scale power gain the controller can predict from a position alone:
        38.901 LOS probability x LOS gain + (1 - p) x NLOS gain, no shadowing."""
        p = self.p_los(np.hypot(x, y)) if self.cfg.los_probability else np.ones_like(x)
        g_los = 10.0 ** (-db_fn(x, y, np.ones_like(x, dtype=bool)) / 10.0)
        g_nlos = 10.0 ** (-db_fn(x, y, np.zeros_like(x, dtype=bool)) / 10.0)
        return p * g_los + (1.0 - p) * g_nlos

    def _g_position_only(self, rx_hat) -> torch.Tensor:
        """RIS->car channel known to the controller when it knows ONLY the (tracked) car
        positions: deterministic geometric (LOS) array response at the estimated position and
        the mean large-scale gain at that position.  Unknown: LOS/NLOS state, shadowing and
        the per-element scattered (Rician / Rayleigh) part.  The true channel is unchanged."""
        c = self.cfg
        x, y = rx_hat
        if c.channel_model == "pair":
            gain = self._mean_gain_lin(x, y, lambda xx, yy, los: self.pl_db(np.hypot(xx, yy), los))
            geo, _ = self._los_geo(x, y)
            return self._t(c.beta * np.sqrt(gain)).unsqueeze(-1) * geo
        gain = self._mean_gain_lin(x, y, self.excess_loss_db)
        amp, ph = self._user_hop(x, y)
        return self._t(c.beta * np.sqrt(gain)).unsqueeze(-1) * amp * torch.polar(torch.ones_like(ph), ph)

    def _hops_full(self, rx_true, rx_hat, g_nlos_hat):
        c = self.cfg
        if c.channel_model == "pair":
            return super()._hops(rx_true, rx_hat, g_nlos_hat)
        la_r, ns_r = self._k_scales(self.los_r, self.k_r_db)
        ex_db = self.excess_loss_db(*rx_true, self.los_r) + self.sf_r
        scale = self._t(c.beta * 10.0 ** (-ex_db / 20.0)).unsqueeze(-1)
        amp, ph = self._user_hop(*rx_true)
        g = scale * amp * (la_r * torch.polar(torch.ones_like(ph), ph) + ns_r * self.g_nlos_true)
        if c.alignment == "perfect":
            g_hat = g
        else:
            amp_h, ph_h = self._user_hop(*rx_hat)
            g_hat = scale * amp_h * (la_r * torch.polar(torch.ones_like(ph_h), ph_h) + ns_r * g_nlos_hat)
            del amp_h, ph_h
        dz = c.ris_height_m - c.user_height_m
        self.d_ur = np.sqrt(np.hypot(*rx_true) ** 2 + dz ** 2)
        self.pl_r_db = 20.0 * np.log10(4.0 * math.pi * self.d_ur / self.wavelength) + ex_db
        self.d_ut = np.full_like(self.d_ur, math.hypot(c.tower_dist_m, self.tower_xyz[2]))
        del amp, ph
        return self.h_tower, g, g_hat

    switch_bonus: float = 0.0

    def _keep_bonus(self, Uc: torch.Tensor) -> torch.Tensor:
        """Add switch_bonus (utility units) to the candidate 'last frame's owner' of the current tile.
        With switch_bonus = omega_X the greedy look-ahead maximises the learners' return
        (utility minus change cost) instead of the utility alone."""
        if self.switch_bonus == 0.0 or self.t >= self.J:
            return Uc
        prev = self.prev_owner[:, self.t]
        has = prev >= 0
        bonus = torch.zeros_like(Uc)
        bonus[has, prev[has].clamp(max=Uc.shape[1] - 1)] = float(self.switch_bonus)
        return Uc + bonus

    def _metrics_S(self, S: torch.Tensor):
        if self.cfg.access != "ofdma":
            return super()._metrics_S(S)
        tot = S.sum(-1)
        rate = torch.log2(1.0 + tot.real ** 2 + tot.imag ** 2)
        return rate, torch.zeros_like(rate)

    @torch.no_grad()
    def greedy_action(self) -> torch.Tensor:
        """One-step lookahead on the estimated channel (OFDMA: a chunk changes every user's signal)."""
        if self.cfg.access != "ofdma":
            return super().greedy_action()
        D = self.delta_hat[:, self.t]
        new = self.S_hat.sum(-1).unsqueeze(1) + D.transpose(1, 2)
        rate = torch.log2(1.0 + new.real ** 2 + new.imag ** 2)
        _, _, Uc = self._utility(rate)
        if self.cfg.include_cancellation:
            Uc = torch.cat([Uc, self.U_hat.unsqueeze(1)], dim=1)
        Uc = self._keep_bonus(Uc)
        Uc = Uc.masked_fill(~self.action_mask(), float("-inf"))
        return Uc.argmax(dim=1)

    def throughput_mbps(self, sum_rate: float) -> float:
        """Cell throughput from the sum of per-user spectral efficiencies."""
        share = 1.0 / self.N if self.cfg.access == "ofdma" else 1.0
        return sum_rate * self.cfg.bandwidth_mhz * share

    def link_budget(self) -> Dict[str, Any]:
        lb = super().link_budget()
        c = self.cfg
        if c.channel_model != "tang":
            return lb
        ht = self.h_tower.abs() ** 2
        out = {"tower_xyz_m": [round(v, 1) for v in self.tower_xyz],
               "elem_gain_dbi": 10 * math.log10(self.elem_gain),
               "tower_hop_snr_per_elem_db": float(10 * torch.log10(ht.mean()))}
        for d in (10.0, 50.0, 100.0):
            amp, _ = self._user_hop(np.array([[0.0]]), np.array([[d]]))
            a = (self.h_tower.abs() * amp * c.beta).sum().item()
            out[f"snr_full_ris_{int(d)}m_db"] = 20 * math.log10(a)
            out[f"snr_one_chunk_{int(d)}m_db"] = 20 * math.log10(a * self.C / self.M)
        lb.update(out)
        return lb


@torch.no_grad()
def _matching_plan(env: RISEnv) -> torch.Tensor:
    """Tile owners of the whole frame from one linear assignment (Hungarian method,
    scipy linear_sum_assignment) on the estimated channel, computed at the start of the frame.
      utility(tile c -> user u) = (1 + Q_u) * |Delta_hat[c,u,u]| / mean|Delta_hat|   (max-weight / PF)
                                  + w_reconf  if u owned tile c last frame             (change cost)
    Every user has ceil(J/N) slots (equal-share capacity); the first slot of every user carries a
    large bonus, so every user gets at least one tile (the coverage guard).  Interference and the
    coherent (non-linear) rate are ignored -- that is the approximation of the matching baseline."""
    from scipy.optimize import linear_sum_assignment
    B, J, N = env.B, env.J, env.N
    amp = env.delta_hat.diagonal(dim1=2, dim2=3).abs()
    amp = amp / amp.mean(dim=(1, 2), keepdim=True).clamp_min(1e-12)
    util = (1.0 + env.Q).unsqueeze(1) * amp
    if env.cfg.w_reconf > 0:
        prev = env.prev_owner
        keep = (prev.unsqueeze(-1) == torch.arange(N, device=prev.device)).to(util.dtype)
        util = util + float(env.cfg.w_reconf) * keep
    cap = math.ceil(J / N)
    big = 1e3
    U = util.double().cpu().numpy()
    plan = np.empty((B, J), dtype=np.int64)
    bonus = np.zeros(N * cap)
    bonus[::cap] = big
    cols = np.repeat(np.arange(N), cap)
    for b in range(B):
        r, c = linear_sum_assignment(-(U[b][:, cols] + bonus))
        plan[b, r] = cols[c]
    return torch.as_tensor(plan, device=env.delta_hat.device)


@torch.no_grad()
def matching_policy(env: RISEnv, obs: torch.Tensor) -> torch.Tensor:
    if env.t == 0 or getattr(env, "_match_plan", None) is None:
        env._match_plan = _matching_plan(env)
    a = env._match_plan[:, env.t]
    mask = env.action_mask()
    ok = mask.gather(1, a.unsqueeze(1)).squeeze(1)
    return torch.where(ok, a, env.greedy_action())


def greedy_switch_policy(kappa: float):
    """Tunable rule family: greedy look-ahead + kappa per kept owner."""
    @torch.no_grad()
    def pol(env: RISEnv, obs: torch.Tensor) -> torch.Tensor:
        env.switch_bonus = float(kappa)
        try:
            return env.greedy_action()
        finally:
            env.switch_bonus = 0.0
    return pol


SWITCH_KAPPAS = {"0p25": 0.25, "0p5": 0.5, "1": 1.0, "2": 2.0, "4": 4.0, "8": 8.0}
BASELINES = {**BASELINES, "matching": matching_policy,
             **{f"greedy_sw{k}": greedy_switch_policy(v) for k, v in SWITCH_KAPPAS.items()}}
