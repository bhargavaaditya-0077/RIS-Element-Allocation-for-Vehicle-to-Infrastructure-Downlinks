"""Temporal reliability over the 200 ms window.

Per-user virtual queues, coverage over the window of 20 frames (a user is reliable when covered in at least 70% of
them), the queue and rotation variants of coverage-greedy, and the rollout of one full window.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, Dict

import torch

from environment.link_budget import (
    ALIGNMENTS, BASELINES as _BASELINES_LINK_BUDGET, N_GLOBAL_FEATS, LinkBudgetConfig,
    RISEnv as _LinkBudgetEnv, coverage_greedy_policy, coverage_upper_bound,
    make_random_policy, rollout,
)

N_USER_FEATS = 12
N_USER_FEATS_LINK_BUDGET = 8


@dataclass
class ReliabilityConfig(LinkBudgetConfig):
    rho: float = 0.7
    w_queue: float = 1.0
    queue_max: float = 10.0
    queue_credit: str = "partial"
    queue_soft_db: float = 1.0
    rotate_min: float = 1.0

    @classmethod
    def from_yaml(cls, cfg: Dict[str, Any]) -> "ReliabilityConfig":
        base = LinkBudgetConfig.from_yaml(cfg).to_dict()
        t = cfg.get("time_fairness", {})
        return cls(**base, rho=float(t.get("rho", 0.7)), w_queue=float(t.get("w_queue", 1.0)),
                   queue_max=float(t.get("queue_max", 10.0)),
                   queue_credit=str(t.get("queue_credit", "partial")),
                   queue_soft_db=float(t.get("queue_soft_db", 1.0)),
                   rotate_min=float(t.get("rotate_min", 1.0)))


class RISEnv(_LinkBudgetEnv):
    """Per-user virtual queues for coverage over the reliability window."""

    def __init__(self, cfg: ReliabilityConfig, num_envs: int,
                 device: str | torch.device = "cuda", seed: int = 0):
        super().__init__(cfg, num_envs, device, seed)
        self.cfg: ReliabilityConfig = cfg
        self.W = int(cfg.redrop_every)
        self.base_dim = self.N * N_USER_FEATS + N_GLOBAL_FEATS
        self.state_dim = self.base_dim + (self.N * self.N if cfg.edge_features else 0)
        self._reset_time_state()

    def _reset_time_state(self) -> None:
        z = lambda: torch.zeros(self.B, self.N, device=self.device)
        self.Q, self.cov_cnt, self.since, self.rate_sum = z(), z(), z(), z()
        self.n_frames = 0

    @torch.no_grad()
    def new_frame(self) -> None:
        redrop = self._frames_since_drop is None or self._frames_since_drop >= self.cfg.redrop_every
        super().new_frame()
        if redrop:
            self._reset_time_state()

    @torch.no_grad()
    def end_frame(self) -> None:
        """Advance the virtual queues with the TRUE rates of the frame just played."""
        c = self.cfg
        cov = (self.rate >= c.r_min - 1e-6).float()
        self.Q = (self.Q + c.rho - cov).clamp(0.0, c.queue_max)
        self.cov_cnt += cov
        self.since = torch.where(cov > 0, torch.zeros_like(self.since), self.since + 1.0)
        self.rate_sum += self.rate
        self.n_frames += 1

    def urgency(self) -> torch.Tensor:
        """(B,N) a_i in [a_min, 1]: how badly user i still needs coverage this window."""
        c = self.cfg
        need = torch.ceil(torch.tensor(c.rho * self.W - 1e-6)).item() - self.cov_cnt
        left = max(1, self.W - self.n_frames)
        u = (need / left / max(c.rho, 1e-6)).clamp(0.0, 1.0)
        u = torch.where(need > left, torch.zeros_like(u), u)
        return c.rotate_min + (1.0 - c.rotate_min) * u

    def time_metrics(self) -> Dict[str, Any]:
        f = max(1, self.n_frames)
        tc = self.cov_cnt / f
        avg = self.rate_sum / f
        tj = avg.sum(-1) ** 2 / (self.N * (avg ** 2).sum(-1)).clamp_min(1e-12)
        return {
            "frames": self.n_frames,
            "reliable_users": (tc >= self.cfg.rho - 1e-6).sum(1).float().mean().item(),
            "never_covered": (self.cov_cnt == 0).sum(1).float().mean().item(),
            "min_time_cov": tc.min(1).values.mean().item(),
            "mean_time_cov": tc.mean().item(),
            "time_jfi": tj.mean().item(),
            "time_cov_sorted": tc.sort(dim=1).values.mean(0).tolist(),
        }

    def _utility(self, rate: torch.Tensor):
        sr, jfi, U = super()._utility(rate)
        c = self.cfg
        if not hasattr(self, "Q"):
            return sr, jfi, U
        shape = (self.B, *([1] * (rate.dim() - 2)), self.N)
        if c.rotate_min < 1.0:
            a = self.urgency().view(shape)
            per = c.w_coverage * rate.clamp(max=c.r_min) / c.r_min
            if c.w_power > 0.0:
                per = per + c.w_power * (self.power_margin_db(rate).clamp(-c.power_floor_db, 0.0)
                                         / c.power_floor_db)
            U = U - ((1.0 - a) * per).sum(-1)
        if c.w_queue > 0.0:
            Q = self.Q.view(shape)
            if c.queue_credit == "threshold":
                credit = torch.sigmoid(self.power_margin_db(rate) / c.queue_soft_db)
            else:
                credit = rate.clamp(max=c.r_min) / c.r_min
            U = U + c.w_queue * (Q * credit).sum(-1)
        return sr, jfi, U

    def _obs(self) -> torch.Tensor:
        B, N = self.B, self.N
        base = super()._obs()
        u8 = base[:, : N * N_USER_FEATS_LINK_BUDGET].view(B, N, N_USER_FEATS_LINK_BUDGET)
        tc = self.cov_cnt / self.n_frames if self.n_frames else torch.full_like(self.Q, self.cfg.rho)
        extra = torch.stack([self.Q / self.cfg.queue_max, tc,
                             (self.since / max(1, self.W)).clamp(max=1.0), self.urgency()], dim=-1)
        u = torch.cat([u8, extra], dim=-1)
        return torch.cat([u.reshape(B, -1), base[:, N * N_USER_FEATS_LINK_BUDGET:]], dim=1)


def obs_drop_user_feats(obs: torch.Tensor, N: int, keep: int) -> torch.Tensor:
    """Keep the first `keep` user features."""
    B = obs.shape[0]
    u = obs[:, : N * N_USER_FEATS].view(B, N, N_USER_FEATS)[..., :keep]
    return torch.cat([u.reshape(B, -1), obs[:, N * N_USER_FEATS:]], dim=1)



@torch.no_grad()
def queue_cov_greedy_policy(env: RISEnv, obs: torch.Tensor, margin_db: float = 1.0) -> torch.Tensor:
    """Max-weight coverage rule: among uncovered users that can still reach
    r_min with the chunks left, serve the one with the lowest
    chunks-needed / (1 + Q_i); leftovers -> greedy."""
    N = env.N
    mask = env.action_mask()[:, :N]
    cur = env.S_hat.diagonal(dim1=1, dim2=2).abs()
    req = torch.sqrt(env.gamma_min * 10.0 ** (margin_db / 10.0) * (1.0 + env.interf_hat))
    need = (req - cur).clamp_min(0.0) / env.chunk_amp
    left = float(env.J - env.t)
    cand = mask & (need > 0) & (need <= left)
    score = (need / (1.0 + env.Q)).masked_fill(~cand, float("inf"))
    return torch.where(cand.any(1), score.argmin(dim=1), env.greedy_action())


@torch.no_grad()
def rotate_cov_greedy_policy(env: RISEnv, obs: torch.Tensor, margin_db: float = 1.0) -> torch.Tensor:
    """Rotation rule (earliest-deadline-first + cheapest-first):
      must-serve users (slack 0: frames left == covered frames still needed)
      first, then other users that still need coverage and can still reach
      rho, cheapest first; secured or hopeless users only if nobody else can
      be covered.  Leftovers -> greedy."""
    N = env.N
    mask = env.action_mask()[:, :N]
    cur = env.S_hat.diagonal(dim1=1, dim2=2).abs()
    req = torch.sqrt(env.gamma_min * 10.0 ** (margin_db / 10.0) * (1.0 + env.interf_hat))
    need = (req - cur).clamp_min(0.0) / env.chunk_amp
    left = float(env.J - env.t)
    cand = mask & (need > 0) & (need <= left)
    need_cov = torch.ceil(torch.tensor(env.cfg.rho * env.W - 1e-6)).item() - env.cov_cnt
    frames_left = env.W - env.n_frames
    slack = frames_left - need_cov
    live = cand & (need_cov > 0) & (slack >= 0)
    must = live & (slack <= 0)
    cand = torch.where(must.any(1, keepdim=True), must,
                       torch.where(live.any(1, keepdim=True), live, cand))
    score = need.masked_fill(~cand, float("inf"))
    return torch.where(cand.any(1), score.argmin(dim=1), env.greedy_action())


Policy = Callable[[RISEnv, torch.Tensor], torch.Tensor]


@torch.no_grad()
def rollout_window(env: RISEnv, policy: Policy, frames: int | None = None) -> Dict[str, Any]:
    """Play one full window (one drop, W frames) with queues advancing.
    Use a FRESH env (first new_frame() drops users)."""
    frames = frames or env.W
    per = []
    for _ in range(frames):
        env.new_frame()
        per.append(rollout(env, policy))
        env.end_frame()
    avg = {k: sum(r[k] for r in per) / len(per) for k in per[0]}
    return {**avg, **env.time_metrics()}


BASELINES = {**_BASELINES_LINK_BUDGET, "queue_cov_greedy": queue_cov_greedy_policy,
             "rotate_cov_greedy": rotate_cov_greedy_policy}
