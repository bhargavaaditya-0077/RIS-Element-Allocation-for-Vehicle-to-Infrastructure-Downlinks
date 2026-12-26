"""Channel tracking.

Kalman filter per user on the positions sounded every 0.5 ms (10 cm RMS error), prediction to the time at which the
configuration is used, and the channel-uncertainty features of the state.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any, Callable, Dict

import numpy as np
import torch

from environment.reliability import (
    BASELINES, N_GLOBAL_FEATS, ReliabilityConfig, RISEnv as _ReliabilityEnv,
    coverage_greedy_policy, coverage_upper_bound, make_random_policy, rollout,
    rollout_window,
)

ALIGNMENTS = ("perfect", "tracked", "predictive", "stale")
N_USER_FEATS = 14
N_USER_FEATS_RELIABILITY = 12


@dataclass
class TrackingConfig(ReliabilityConfig):
    slots_per_frame: int = 20
    accel_std: float = 3.0
    nis_gate: float = 16.0

    @classmethod
    def from_yaml(cls, cfg: Dict[str, Any]) -> "TrackingConfig":
        base = ReliabilityConfig.from_yaml(cfg).to_dict()
        t = cfg.get("tracking", {})
        return cls(**base, slots_per_frame=int(t.get("slots_per_frame", 20)),
                   accel_std=float(t.get("accel_std", 3.0)),
                   nis_gate=float(t.get("nis_gate", 16.0)))


class RISEnv(_ReliabilityEnv):
    """Kalman position tracking and channel-uncertainty features."""

    def __init__(self, cfg: TrackingConfig, num_envs: int,
                 device: str | torch.device = "cuda", seed: int = 0):
        super().__init__(cfg, num_envs, device, seed)
        self.cfg: TrackingConfig = cfg
        self.base_dim = self.N * N_USER_FEATS + N_GLOBAL_FEATS
        self.state_dim = self.base_dim + (self.N * self.N if cfg.edge_features else 0)

    def _kf_init(self, z: np.ndarray):
        c = self.cfg
        R = (c.pos_error_m / math.sqrt(2.0)) ** 2
        vmax = c.speed_kmh_max / 3.6
        return {"p": z.copy(), "v": np.zeros_like(z), "P11": np.full_like(z, max(R, 1e-12)),
                "P12": np.zeros_like(z), "P22": np.full_like(z, vmax ** 2)}

    def _kf_step(self, s, z: np.ndarray, dt: float) -> None:
        c = self.cfg
        q = c.accel_std ** 2
        R = max((c.pos_error_m / math.sqrt(2.0)) ** 2, 1e-12)
        s["p"] = s["p"] + dt * s["v"]
        s["P11"] = s["P11"] + 2 * dt * s["P12"] + dt * dt * s["P22"] + q * dt ** 3 / 3
        s["P12"] = s["P12"] + dt * s["P22"] + q * dt ** 2 / 2
        s["P22"] = s["P22"] + q * dt
        y = z - s["p"]
        jump = y * y / (s["P11"] + R) > self.cfg.nis_gate
        if jump.any():
            vmax2 = (self.cfg.speed_kmh_max / 3.6) ** 2
            s["P22"] = np.where(jump, s["P22"] + vmax2, s["P22"])
            s["P11"] = np.where(jump, s["P11"] + R, s["P11"])
        S = s["P11"] + R
        k1, k2 = s["P11"] / S, s["P12"] / S
        s["p"] = s["p"] + k1 * y
        s["v"] = s["v"] + k2 * y
        P11, P12, P22 = s["P11"], s["P12"], s["P22"]
        s["P11"] = (1 - k1) * P11
        s["P12"] = (1 - k1) * P12
        s["P22"] = P22 - k2 * P12

    def _measure(self, truth_x: np.ndarray, truth_y: np.ndarray) -> None:
        """Feed one slot measurement (10 cm RMS) into both axes' filters."""
        sig = self.cfg.pos_error_m / math.sqrt(2.0)
        zx = truth_x + sig * self.rng_err.standard_normal(truth_x.shape)
        zy = truth_y + sig * self.rng_err.standard_normal(truth_y.shape)
        dt = self.cfg.frame_ms * 1e-3 / self.cfg.slots_per_frame
        if self._kf is None:
            self._kf = {"x": self._kf_init(zx), "y": self._kf_init(zy)}
        else:
            self._kf_step(self._kf["x"], zx, dt)
            self._kf_step(self._kf["y"], zy, dt)

    def _track_frame(self, x0: np.ndarray, y0: np.ndarray) -> None:
        """Slots of the frame that ends at the current position (x0,y0 = previous)."""
        S = self.cfg.slots_per_frame
        for k in range(S):
            f = (k + 1) / S
            self._measure(x0 + f * (self.ur_x - x0), y0 + f * (self.ur_y - y0))

    def _drop(self) -> None:
        super()._drop()
        self._kf = None
        if self.cfg.alignment == "tracked":
            T = self.cfg.frame_ms * 1e-3
            vx = self.speed_ms * np.sin(self.heading)
            vy = self.speed_ms * np.cos(self.heading)
            self._track_frame(self.ur_x - vx * T, self.ur_y - vy * T)

    def _move(self) -> None:
        x0, y0 = self.ur_x.copy(), self.ur_y.copy()
        super()._move()
        if self.cfg.alignment == "tracked":
            self._track_frame(x0, y0)

    def _rx_estimate(self, rx_true):
        if self.cfg.alignment != "tracked":
            return super()._rx_estimate(rx_true)
        tau = self.tau
        kx, ky = self._kf["x"], self._kf["y"]
        return (kx["p"] + kx["v"] * tau, ky["p"] + ky["v"] * tau)

    def pos_std_m(self) -> np.ndarray:
        """(B,N) predicted RMS position error at the time of use (m)."""
        c = self.cfg
        if c.alignment == "perfect":
            return np.zeros((self.B, self.N))
        if c.alignment != "tracked" or self._kf is None:
            return np.full((self.B, self.N), c.pos_error_m)
        tau = self.tau
        var = 0.0
        for a in ("x", "y"):
            s = self._kf[a]
            var = var + s["P11"] + 2 * tau * s["P12"] + tau * tau * s["P22"]
        return np.sqrt(np.maximum(var, 0.0))

    def unpredictable_share(self) -> np.ndarray:
        """(B,N) share of the RIS->user channel power the predictor cannot know."""
        if self.cfg.alignment == "perfect":
            return np.zeros((self.B, self.N))
        k = np.where(self.los_r, 10.0 ** (self.k_r_db / 10.0), 0.0)
        return (1.0 / (k + 1.0)) * (1.0 - np.clip(self.rho_tau, -1.0, 1.0) ** 2)

    @torch.no_grad()
    def _build_channels(self) -> None:
        super()._build_channels()
        self.pos_std = self.pos_std_m()
        self._unc = torch.stack([
            self._t(np.clip(self.pos_std / self.wavelength, 0.0, 3.0)),
            self._t(self.unpredictable_share()),
        ], dim=-1)

    def _obs(self) -> torch.Tensor:
        B, N = self.B, self.N
        base = super()._obs()
        u12 = base[:, : N * N_USER_FEATS_RELIABILITY].view(B, N, N_USER_FEATS_RELIABILITY)
        u = torch.cat([u12, self._unc], dim=-1)
        return torch.cat([u.reshape(B, -1), base[:, N * N_USER_FEATS_RELIABILITY:]], dim=1)



Policy = Callable[[RISEnv, torch.Tensor], torch.Tensor]
