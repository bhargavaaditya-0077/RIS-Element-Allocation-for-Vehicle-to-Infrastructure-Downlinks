"""Reconfiguration cost.

Owner changes of the tiles between frames, the change cost omega_X of the utility, the last-frame allocation in the
state, and the sticky coverage-greedy rule.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any, Callable, Dict

import torch

from environment.tracking import (
    ALIGNMENTS, BASELINES as _BASELINES_TRACKING, N_GLOBAL_FEATS, TrackingConfig,
    RISEnv as _TrackingEnv, coverage_greedy_policy, coverage_upper_bound,
    make_random_policy, rollout,
)
from environment.tracking import N_USER_FEATS as N_USER_FEATS_TRACKING

N_USER_FEATS = 16


@dataclass
class ReconfigurationConfig(TrackingConfig):
    w_reconf: float = 0.5

    @classmethod
    def from_yaml(cls, cfg: Dict[str, Any]) -> "ReconfigurationConfig":
        base = TrackingConfig.from_yaml(cfg).to_dict()
        r = cfg.get("reconfiguration", {})
        return cls(**base, w_reconf=float(r.get("w_reconf", 0.5)))


class RISEnv(_TrackingEnv):
    """Owner-change cost; last-frame allocation in the state."""

    def __init__(self, cfg: ReconfigurationConfig, num_envs: int,
                 device: str | torch.device = "cuda", seed: int = 0):
        super().__init__(cfg, num_envs, device, seed)
        self.cfg: ReconfigurationConfig = cfg
        self.base_dim = self.N * N_USER_FEATS + N_GLOBAL_FEATS
        self.state_dim = self.base_dim + (self.N * self.N if cfg.edge_features else 0)
        self.map_bits = math.ceil(math.log2(self.N + 1))
        self._reset_reconf_state()

    def _reset_reconf_state(self) -> None:
        B, J, d = self.B, self.J, self.device
        self.prev_owner = torch.full((B, J), -1, dtype=torch.long, device=d)
        self.prev_L = torch.zeros(B, self.N, device=d)
        self.prev_state = None
        self.rc_chunks = torch.zeros(B, device=d)
        self.rc_flips = torch.zeros(B, device=d)
        self.rc_frames = 0

    @torch.no_grad()
    def new_frame(self) -> None:
        redrop = self._frames_since_drop is None or self._frames_since_drop >= self.cfg.redrop_every
        super().new_frame()
        if redrop:
            self._reset_reconf_state()

    @torch.no_grad()
    def reset_episode(self) -> torch.Tensor:
        self.n_changed = torch.zeros(self.B, device=self.device)
        return super().reset_episode()

    def _changed(self, a: torch.Tensor) -> torch.Tensor:
        prev = self.prev_owner[:, self.t]
        return ((prev >= 0) & (a.long() != prev)).float()

    @torch.no_grad()
    def step(self, action: torch.Tensor):
        ch = self._changed(action)
        self.n_changed += ch
        obs, rew, done, info = super().step(action)
        rew = rew - self.cfg.reward_scale * self.cfg.w_reconf * ch
        return obs, rew, done, info

    def element_state(self, owner: torch.Tensor) -> torch.Tensor:
        """(B,J,C) 3-bit code of every element for an allocation (off -> 0)."""
        B, N, J, C = self.B, self.N, self.J, self.C
        pc = self.phase_code.view(B, N, J, C)
        idx = owner.clamp(0, N - 1)[:, None, :, None].expand(-1, 1, -1, C)
        st = pc.gather(1, idx).squeeze(1)
        return torch.where((owner < N)[..., None], st, torch.zeros_like(st))

    @torch.no_grad()
    def end_frame(self) -> None:
        super().end_frame()
        own = self.actions.clone()
        st = self.element_state(own)
        if self.prev_state is not None:
            self.rc_chunks += (own != self.prev_owner).float().sum(1)
            self.rc_flips += (st != self.prev_state).float().sum((1, 2))
            self.rc_frames += 1
        self.prev_owner, self.prev_state = own, st
        self.prev_L = self.L.clone()

    def time_metrics(self) -> Dict[str, Any]:
        out = super().time_metrics()
        f = max(1, self.rc_frames)
        ch = (self.rc_chunks / f).mean().item()
        fl = (self.rc_flips / f).mean().item()
        out.update({
            "reconf_chunks": ch,
            "reconf_frac": ch / self.J,
            "elem_flips": fl,
            "flip_frac": fl / self.M,
            "map_kbps": ch * self.map_bits / self.cfg.frame_ms,
        })
        return out

    def _obs(self) -> torch.Tensor:
        B, N, J = self.B, self.N, self.J
        base = super()._obs()
        u14 = base[:, : N * N_USER_FEATS_TRACKING].view(B, N, N_USER_FEATS_TRACKING)
        if self.t < J:
            prev = self.prev_owner[:, self.t]
            mine = (prev.unsqueeze(1) == torch.arange(N, device=self.device)).float()
        else:
            mine = torch.zeros(B, N, device=self.device)
        extra = torch.stack([mine, self.prev_L * (N / J)], dim=-1)
        u = torch.cat([u14, extra], dim=-1)
        return torch.cat([u.reshape(B, -1), base[:, N * N_USER_FEATS_TRACKING:]], dim=1)



@torch.no_grad()
def sticky_cov_greedy_policy(env: RISEnv, obs: torch.Tensor, margin_db: float = 1.0) -> torch.Tensor:
    """coverage_greedy with owner hysteresis: the chunk stays with last frame's
    owner if that user is still a coverage candidate (needs chunks and can
    still reach r_min); leftover chunks stay with their owner if allowed."""
    N = env.N
    full = env.action_mask()
    mask = full[:, :N]
    cur = env.S_hat.diagonal(dim1=1, dim2=2).abs()
    req = torch.sqrt(env.gamma_min * 10.0 ** (margin_db / 10.0) * (1.0 + env.interf_hat))
    need = (req - cur).clamp_min(0.0) / env.chunk_amp
    left = float(env.J - env.t)
    cand = mask & (need > 0) & (need <= left)
    a = need.masked_fill(~cand, float("inf")).argmin(dim=1)
    base = torch.where(cand.any(1), a, env.greedy_action())
    prev = env.prev_owner[:, env.t]
    has = prev >= 0
    keep_cov = has & (prev < N) & cand.gather(1, prev.clamp(0, N - 1)[:, None]).squeeze(1)
    keep_left = has & ~cand.any(1) & full.gather(1, prev.clamp(0, full.shape[1] - 1)[:, None]).squeeze(1)
    return torch.where(keep_cov | keep_left, prev.clamp(0, full.shape[1] - 1), base)


Policy = Callable[[RISEnv, torch.Tensor], torch.Tensor]


@torch.no_grad()
def rollout_window(env: RISEnv, policy: Policy, frames: int | None = None) -> Dict[str, Any]:
    """One full window (one drop, W frames), queues and reconfiguration tracked."""
    frames = frames or env.W
    per = []
    for _ in range(frames):
        env.new_frame()
        per.append(rollout(env, policy))
        env.end_frame()
    avg = {k: sum(r[k] for r in per) / len(per) for k in per[0]}
    return {**avg, **env.time_metrics()}


BASELINES = {**_BASELINES_TRACKING, "sticky_cov_greedy": sticky_cov_greedy_policy}
