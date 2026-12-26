"""Urban propagation and the element-level near-field geometry of the RIS links.

3GPP TR 38.901 UMi street-canyon path loss, LOS probability, shadowing and Rician fading with Doppler, element
positions of the 64 x 64 surface, and the 3-bit phase configuration of every tile towards its owner.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any, Dict, Tuple

import numpy as np
import torch
import torch.nn.functional as F
from scipy.special import j0

from environment.core import (
    C_LIGHT, N_GLOBAL_FEATS, N_USER_FEATS, CoreConfig,
    RISEnv as _CoreEnv, rollout, make_random_policy,
    round_robin_policy, greedy_policy, BASELINES, Policy,
)

ALIGNMENTS = ("perfect", "predictive", "stale")


@dataclass
class PropagationConfig(CoreConfig):
    pathloss_model: str = "3gpp_umi"
    near_field: bool = True
    element_spacing_lambda: float = 0.5
    los_probability: bool = True
    tx_hop_los: bool = True
    shadowing: bool = True
    sf_std_los_db: float = 4.0
    sf_std_nlos_db: float = 7.82
    sf_corr_los_m: float = 10.0
    sf_corr_nlos_m: float = 13.0
    k_mean_db: float = 9.0
    k_std_db: float = 5.0
    alignment: str = "predictive"
    csi_delay_ms: float = 5.0
    pos_error_m: float = 0.1

    @classmethod
    def from_yaml(cls, cfg: Dict[str, Any]) -> "PropagationConfig":
        base = CoreConfig.from_yaml(cfg).to_dict()
        ch = cfg.get("channel", {})
        al = cfg.get("alignment", {})
        out = cls(
            **base,
            pathloss_model=str(ch.get("pathloss_model", "3gpp_umi")),
            near_field=bool(ch.get("near_field", True)),
            element_spacing_lambda=float(ch.get("element_spacing_lambda", 0.5)),
            los_probability=bool(ch.get("los_probability", True)),
            tx_hop_los=bool(ch.get("tx_hop_los", True)),
            shadowing=bool(ch.get("shadowing", True)),
            sf_std_los_db=float(ch.get("sf_std_los_db", 4.0)),
            sf_std_nlos_db=float(ch.get("sf_std_nlos_db", 7.82)),
            sf_corr_los_m=float(ch.get("sf_corr_los_m", 10.0)),
            sf_corr_nlos_m=float(ch.get("sf_corr_nlos_m", 13.0)),
            k_mean_db=float(ch.get("k_mean_db", 9.0)),
            k_std_db=float(ch.get("k_std_db", 5.0)),
            alignment=str(al.get("mode", "predictive")),
            csi_delay_ms=float(al.get("csi_delay_ms", 5.0)),
            pos_error_m=float(al.get("pos_error_m", 0.1)),
        )
        if out.alignment not in ALIGNMENTS + ("tracked",):
            raise ValueError(f"alignment.mode must be one of {ALIGNMENTS}")
        return out


class RISEnv(_CoreEnv):
    """Urban propagation and near-field element-level channel."""

    def __init__(self, cfg: PropagationConfig, num_envs: int,
                 device: str | torch.device = "cuda", seed: int = 0):
        super().__init__(cfg, num_envs, device, seed)
        self.cfg: PropagationConfig = cfg
        self.rng_err = np.random.default_rng(seed + 7919)
        s = cfg.element_spacing_lambda * self.wavelength
        self._ex = (self._cols - (cfg.M_cols - 1) / 2.0) * s
        self._ez = (self._rows - (cfg.M_rows - 1) / 2.0) * s
        side = cfg.M_cols * s
        self.aperture_m = side
        self.fraunhofer_m = (2 * side ** 2 / self.wavelength,
                             2 * (side * math.sqrt(2)) ** 2 / self.wavelength)

    def p_los(self, d2: np.ndarray) -> np.ndarray:
        d2 = np.maximum(d2, 1e-3)
        p = 18.0 / d2 + np.exp(-d2 / 36.0) * (1.0 - 18.0 / d2)
        return np.where(d2 <= 18.0, 1.0, p)

    def pl_db(self, d2: np.ndarray, los: np.ndarray) -> np.ndarray:
        c = self.cfg
        hb, hu = c.ris_height_m, c.user_height_m
        d3 = np.sqrt(d2 ** 2 + (hb - hu) ** 2)
        if c.pathloss_model == "free_space":
            return self.pl0_db + 10.0 * c.path_loss_exp * np.log10(d3)
        fc = c.carrier_freq_ghz
        dbp = 4.0 * (hb - 1.0) * (hu - 1.0) * fc * 1e9 / C_LIGHT
        pl1 = 32.4 + 21.0 * np.log10(d3) + 20.0 * math.log10(fc)
        pl2 = (32.4 + 40.0 * np.log10(d3) + 20.0 * math.log10(fc)
               - 9.5 * math.log10(dbp ** 2 + (hb - hu) ** 2))
        pl_los = np.where(d2 <= dbp, pl1, pl2)
        pl_nlos = np.maximum(pl_los, 22.4 + 35.3 * np.log10(d3) + 21.3 * math.log10(fc)
                             - 0.3 * (hu - 1.5))
        return np.where(los, pl_los, pl_nlos)

    def _sf_std(self, los: np.ndarray) -> np.ndarray:
        c = self.cfg
        return np.where(los, c.sf_std_los_db, c.sf_std_nlos_db)

    def _k_scales(self, los: np.ndarray, k_db: np.ndarray) -> Tuple[torch.Tensor, torch.Tensor]:
        k = np.where(los, 10.0 ** (k_db / 10.0), 0.0)
        return (self._t(np.sqrt(k / (k + 1.0))).unsqueeze(-1),
                self._t(np.sqrt(1.0 / (k + 1.0))).unsqueeze(-1))

    def _hop_state(self, x: np.ndarray, y: np.ndarray, force_los: bool = False):
        c, shp = self.cfg, x.shape
        d2 = np.hypot(x, y)
        if c.los_probability and c.pathloss_model != "free_space" and not force_los:
            los = self.rng.random(shp) < self.p_los(d2)
        else:
            los = np.ones(shp, dtype=bool)
        if c.pathloss_model == "free_space":
            k_db = np.full(shp, c.k_factor_db)
        else:
            k_db = self.rng.normal(c.k_mean_db, c.k_std_db, shp)
        sf = (self.rng.standard_normal(shp) * self._sf_std(los)
              if c.shadowing and c.pathloss_model != "free_space" else np.zeros(shp))
        return los, k_db, sf

    def _drop(self) -> None:
        B, N, M, c = self.B, self.N, self.M, self.cfg
        T = c.frame_ms * 1e-3
        tau = min(max(c.csi_delay_ms, 0.0) * 1e-3, T)
        self.ut_x, self.ut_y = self._sample_xy((B, N))
        self.ur_x, self.ur_y = self._sample_xy((B, N))
        self.speed_kmh = self.rng.uniform(c.speed_kmh_min, c.speed_kmh_max, (B, N))
        self.speed_ms = self.speed_kmh / 3.6
        self.heading = self.rng.uniform(0.0, 2.0 * math.pi, (B, N))
        self.doppler_hz = self.speed_ms / self.wavelength
        self.rho = j0(2.0 * math.pi * self.doppler_hz * T)
        self.rho_tau = j0(2.0 * math.pi * self.doppler_hz * tau)
        self.rho_rest = j0(2.0 * math.pi * self.doppler_hz * (T - tau))
        self.tau = tau
        self.los_t, self.k_t_db, self.sf_t = self._hop_state(self.ut_x, self.ut_y, force_los=c.tx_hop_los)
        self.los_r, self.k_r_db, self.sf_r = self._hop_state(self.ur_x, self.ur_y)
        self.h_nlos = self._crandn((B, N, M))
        self.g_nlos = self._crandn((B, N, M))
        self._frames_since_drop = 0

    def _move(self) -> None:
        c = self.cfg
        T = c.frame_ms * 1e-3
        step = self.speed_ms * T
        nx = self.ur_x + step * np.sin(self.heading)
        ny = self.ur_y + step * np.cos(self.heading)
        r = np.hypot(nx, ny)
        az = np.arctan2(nx, ny)
        bad = (r > c.max_distance_m) | (r < c.min_distance_m) | (np.abs(az) > self.az_max)
        self.heading = np.where(bad, (self.heading + math.pi) % (2.0 * math.pi), self.heading)
        self.ur_x = np.where(bad, self.ur_x, nx)
        self.ur_y = np.where(bad, self.ur_y, ny)
        if c.shadowing and c.pathloss_model != "free_space":
            dcor = np.where(self.los_r, c.sf_corr_los_m, c.sf_corr_nlos_m)
            a = np.exp(-step / dcor)
            self.sf_r = (a * self.sf_r + np.sqrt(1.0 - a ** 2) * self._sf_std(self.los_r)
                         * self.rng.standard_normal(self.sf_r.shape))
        rr = self._t(self.rho_rest).unsqueeze(-1)
        rc = self._t(np.sqrt(np.clip(1.0 - self.rho_rest ** 2, 0.0, 1.0))).unsqueeze(-1)
        self.g_nlos = rr * self.g_nlos_true + rc * self._crandn(self.g_nlos.shape)

    def _los_geo(self, x: np.ndarray, y: np.ndarray) -> Tuple[torch.Tensor, np.ndarray]:
        """Unit-amplitude LOS array response (B,N,M) and centre distance d3D."""
        c = self.cfg
        dz = c.user_height_m - c.ris_height_m
        r_h = np.hypot(x, y)
        d = np.sqrt(r_h ** 2 + dz ** 2)
        ph0 = self._t(np.mod(2.0 * math.pi * d / self.wavelength, 2.0 * math.pi)).unsqueeze(-1)
        if c.near_field:
            xt = self._t(x).unsqueeze(-1)
            yt = self._t(y).unsqueeze(-1)
            de = torch.sqrt((xt - self._ex) ** 2 + yt ** 2 + (dz - self._ez) ** 2)
            phase = -2.0 * math.pi * (de - self._t(d).unsqueeze(-1)) / self.wavelength - ph0
        else:
            az = np.arctan2(x, y)
            el = np.arctan2(dz, r_h)
            u = self._t(np.sin(az) * np.cos(el)).unsqueeze(-1)
            v = self._t(np.sin(el)).unsqueeze(-1)
            phase = math.pi * (self._cols * u + self._rows * v) - ph0
        return torch.polar(torch.ones_like(phase), phase), d

    def _rx_estimate(self, rx_true):
        """Position the RIS phases are aligned to."""
        c, B, N = self.cfg, self.B, self.N
        if c.alignment == "perfect":
            return rx_true
        base = rx_true if c.alignment in ("predictive", "tracked") else (self.ur_x, self.ur_y)
        sig = c.pos_error_m / math.sqrt(2.0)
        return (base[0] + sig * self.rng_err.standard_normal((B, N)),
                base[1] + sig * self.rng_err.standard_normal((B, N)))

    @torch.no_grad()
    def _build_channels(self) -> None:
        c = self.cfg
        B, N, J, C = self.B, self.N, self.J, self.C
        tau = self.tau
        vx = self.speed_ms * np.sin(self.heading)
        vy = self.speed_ms * np.cos(self.heading)
        rx_true = (self.ur_x + vx * tau, self.ur_y + vy * tau)
        rx_hat = self._rx_estimate(rx_true)

        rt = self._t(self.rho_tau).unsqueeze(-1)
        rc = self._t(np.sqrt(np.clip(1.0 - self.rho_tau ** 2, 0.0, 1.0))).unsqueeze(-1)
        self.g_nlos_true = rt * self.g_nlos + rc * self._crandn(self.g_nlos.shape)
        if c.alignment == "perfect":
            g_nlos_hat = self.g_nlos_true
        elif c.alignment in ("predictive", "tracked"):
            g_nlos_hat = rt * self.g_nlos
        else:
            g_nlos_hat = self.g_nlos

        h, g, g_hat = self._hops(rx_true, rx_hat, g_nlos_hat)

        phi = torch.angle(h * g_hat).neg_()
        phi_q = torch.round(phi / self.q_step) * self.q_step
        self.phase_code = torch.round(phi / self.q_step).to(torch.int16).remainder(2 ** c.phase_bits).to(torch.int8)
        w = h * torch.polar(torch.ones_like(phi_q), phi_q)
        del phi, phi_q, h
        self.g, self.w, self.g_hat = g, w, g_hat

        wp = w.view(B, N, J, C).permute(0, 2, 3, 1)
        self.delta = torch.matmul(g.view(B, N, J, C).permute(0, 2, 1, 3), wp)
        self.delta_hat = (self.delta if g_hat is g else
                          torch.matmul(g_hat.view(B, N, J, C).permute(0, 2, 1, 3), wp))

        P = self.delta_hat.real ** 2 + self.delta_hat.imag ** 2
        self.edge = torch.log1p(P) / 5.0
        own = P.diagonal(dim1=2, dim2=3)
        self.leak = P.sum(dim=2) - own
        amp = own.sqrt()
        self.rel_gain = amp / amp.mean(dim=1, keepdim=True).clamp_min(1e-12) - 1.0
        full = self.delta_hat.diagonal(dim1=2, dim2=3).sum(dim=1)
        full_db = 10.0 * torch.log10(full.real ** 2 + full.imag ** 2 + 1e-12)
        self.ls_feat = (full_db - 40.0) / 15.0
        self.full_snr_db = full_db
        ft = self.delta.diagonal(dim1=2, dim2=3).sum(dim=1)
        self.full_snr_db_true = 10.0 * torch.log10(ft.real ** 2 + ft.imag ** 2 + 1e-12)

    def _hops(self, rx_true, rx_hat, g_nlos_hat):
        """Tx->RIS (h) and RIS->Rx (g, g_hat) per-element channels (B,N,M).
        """
        c = self.cfg
        la_t, ns_t = self._k_scales(self.los_t, self.k_t_db)
        la_r, ns_r = self._k_scales(self.los_r, self.k_r_db)
        geo_h, d_ut = self._los_geo(self.ut_x, self.ut_y)
        geo_g, d_ur = self._los_geo(*rx_true)
        geo_g_hat = geo_g if c.alignment == "perfect" else self._los_geo(*rx_hat)[0]
        self.d_ut, self.d_ur = d_ut, d_ur
        pl_t = self.pl_db(np.hypot(self.ut_x, self.ut_y), self.los_t) + self.sf_t
        pl_r = self.pl_db(np.hypot(*rx_true), self.los_r) + self.sf_r
        self.pl_t_db, self.pl_r_db = pl_t, pl_r
        amp_h = self._t(np.sqrt(self.snr_tx_lin * 10.0 ** (-pl_t / 10.0))).unsqueeze(-1)
        amp_g = self._t(c.beta * np.sqrt(10.0 ** (-pl_r / 10.0))).unsqueeze(-1)

        h = amp_h * (la_t * geo_h + ns_t * self.h_nlos)
        g = amp_g * (la_r * geo_g + ns_r * self.g_nlos_true)
        g_hat = g if c.alignment == "perfect" else amp_g * (la_r * geo_g_hat + ns_r * g_nlos_hat)
        del geo_h, geo_g, geo_g_hat
        return h, g, g_hat


    @torch.no_grad()
    def reset_episode(self) -> torch.Tensor:
        B, N, d = self.B, self.N, self.device
        self.S_hat = torch.zeros(B, N, N, dtype=torch.complex64, device=d)
        self.rate_hat = torch.zeros(B, N, device=d)
        self.interf_hat = torch.zeros(B, N, device=d)
        self.U_hat = torch.full((B,), -self.cfg.w_jfi_penalty * self.cfg.jfi_floor, device=d)
        return super().reset_episode()

    @torch.no_grad()
    def step(self, action: torch.Tensor):
        N = self.N
        a = action.long()
        onehot = F.one_hot(a.clamp(max=N - 1), N).float() * (a < N).unsqueeze(1).float()
        col = (self.delta_hat[:, self.t] * onehot.unsqueeze(1)).sum(-1)
        self.S_hat = self.S_hat + col.unsqueeze(2) * onehot.unsqueeze(1)
        self.rate_hat, self.interf_hat = self._metrics_S(self.S_hat)
        self.U_hat = self._utility(self.rate_hat)[2]
        return super().step(action)

    def _obs(self) -> torch.Tensor:
        B, N, J = self.B, self.N, self.J
        live = self.t < J
        z = torch.zeros(B, N, device=self.device)
        rel = self.rel_gain[:, self.t] if live else z
        leak = torch.log1p(self.leak[:, self.t]) / 5.0 if live else z
        u = torch.stack([self.rate_hat / 5.0, self.L * (N / J), self.ls_feat, rel,
                         torch.log1p(self.interf_hat) / 5.0, leak], dim=-1)
        g = torch.stack([torch.full((B,), self.t / J, device=self.device),
                         self.n_cancel / J], dim=-1)
        parts = [u.reshape(B, -1), g]
        if self.cfg.edge_features:
            e = self.edge[:, self.t] if live else torch.zeros(B, N, N, device=self.device)
            parts.append(e.reshape(B, -1))
        return torch.cat(parts, dim=1)

    @torch.no_grad()
    def greedy_action(self) -> torch.Tensor:
        """One-step-lookahead oracle on the ESTIMATED channel (what a real
        controller could compute), respecting the coverage mask."""
        B, N = self.B, self.N
        D = self.delta_hat[:, self.t]
        P = self.S_hat.real ** 2 + self.S_hat.imag ** 2
        newS = self.S_hat + D
        Pn = newS.real ** 2 + newS.imag ** 2
        tot = P.sum(-1).unsqueeze(1) - P.transpose(1, 2) + Pn.transpose(1, 2)
        sig = P.diagonal(dim1=1, dim2=2).unsqueeze(1).expand(B, N, N).clone()
        sig[:, self._ar, self._ar] = Pn.diagonal(dim1=1, dim2=2)
        interf = (tot - sig).clamp_min(0.0)
        rate = torch.log2(1.0 + sig / (interf + 1.0))
        _, _, Uc = self._utility(rate)
        if self.cfg.include_cancellation:
            Uc = torch.cat([Uc, self.U_hat.unsqueeze(1)], dim=1)
        if hasattr(self, "_keep_bonus"):
            Uc = self._keep_bonus(Uc)
        Uc = Uc.masked_fill(~self.action_mask(), float("-inf"))
        return Uc.argmax(dim=1)

    def link_budget(self) -> Dict[str, float]:
        lb = super().link_budget()
        c = self.cfg
        d = np.array([10.0, 50.0, 100.0])
        pl_l = self.pl_db(d, np.ones(3, bool))
        pl_n = self.pl_db(d, np.zeros(3, bool))
        vmax = c.speed_kmh_max / 3.6
        tau = min(c.csi_delay_ms, c.frame_ms) * 1e-3
        lb.update({
            "PL_LOS_10_50_100_db": [round(float(x), 1) for x in pl_l],
            "PL_NLOS_10_50_100_db": [round(float(x), 1) for x in pl_n],
            "P_LOS_10_50_100": [round(float(x), 3) for x in self.p_los(d)],
            "aperture_m": self.aperture_m,
            "fraunhofer_side_m": self.fraunhofer_m[0],
            "fraunhofer_diag_m": self.fraunhofer_m[1],
            "alignment": c.alignment,
            "csi_delay_ms": c.csi_delay_ms,
            "move_in_tau_at_vmax_m": vmax * tau,
            "rho_tau_at_vmax": float(j0(2 * math.pi * vmax / self.wavelength * tau)),
        })
        return lb
