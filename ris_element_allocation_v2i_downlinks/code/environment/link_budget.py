"""Link-budget state features and the coverage-oriented rules.

Per-user power margin and number of tiles needed to reach the rate threshold (eq. need of the paper), and the rules
max-min SINR and coverage-greedy.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any, Dict

import torch

from environment.propagation import (
    ALIGNMENTS, BASELINES as _BASELINES_PROPAGATION, N_GLOBAL_FEATS, PropagationConfig,
    RISEnv as _PropagationEnv, make_random_policy, rollout,
)

N_USER_FEATS = 8
N_USER_FEATS_PROPAGATION = 6


@dataclass
class LinkBudgetConfig(PropagationConfig):
    w_power: float = 3.0
    power_floor_db: float = 30.0
    w_cov_target: float = 50.0
    cov_target: float = 0.9

    @classmethod
    def from_yaml(cls, cfg: Dict[str, Any]) -> "LinkBudgetConfig":
        base = PropagationConfig.from_yaml(cfg).to_dict()
        r = cfg.get("reward", {})
        return cls(**base,
                   w_power=float(r.get("w_power", 3.0)),
                   power_floor_db=float(r.get("power_floor_db", 30.0)),
                   w_cov_target=float(r.get("w_cov_target", 50.0)),
                   cov_target=float(r.get("cov_target", 0.9)))


class RISEnv(_PropagationEnv):
    """Link-budget features in the state and the reward."""

    def __init__(self, cfg: LinkBudgetConfig, num_envs: int,
                 device: str | torch.device = "cuda", seed: int = 0):
        super().__init__(cfg, num_envs, device, seed)
        self.cfg: LinkBudgetConfig = cfg
        self.gamma_min = 2.0 ** cfg.r_min - 1.0
        self.base_dim = self.N * N_USER_FEATS + N_GLOBAL_FEATS
        self.state_dim = self.base_dim + (self.N * self.N if cfg.edge_features else 0)

    def power_margin_db(self, rate: torch.Tensor) -> torch.Tensor:
        sinr = torch.exp2(rate) - 1.0
        return 10.0 * torch.log10(sinr / self.gamma_min + 1e-12)

    def _utility(self, rate: torch.Tensor):
        sr, jfi, U = super()._utility(rate)
        c = self.cfg
        if c.w_power > 0.0:
            m = self.power_margin_db(rate).clamp(-c.power_floor_db, 0.0) / c.power_floor_db
            U = U + c.w_power * m.sum(-1)
        if c.w_cov_target > 0.0:
            cov = (rate >= c.r_min - 1e-6).float().mean(-1)
            U = U - c.w_cov_target * (c.cov_target - cov).clamp_min(0.0)
        return sr, jfi, U

    @torch.no_grad()
    def _build_channels(self) -> None:
        super()._build_channels()
        own = self.delta_hat.diagonal(dim1=2, dim2=3)
        self.chunk_amp = own.abs().mean(dim=1).clamp_min(1e-12)

    @torch.no_grad()
    def reset_episode(self) -> torch.Tensor:
        obs = super().reset_episode()
        U0 = self._utility(torch.zeros(self.B, self.N, device=self.device))[2]
        self.U = U0.clone()
        self.U_hat = U0.clone()
        return obs

    def _power_feats(self):
        m = (self.power_margin_db(self.rate_hat) / 10.0).clamp(-3.0, 1.0)
        sig = self.S_hat.diagonal(dim1=1, dim2=2)
        cur = sig.abs()
        req = torch.sqrt(self.gamma_min * (1.0 + self.interf_hat))
        need = ((req - cur).clamp_min(0.0) / self.chunk_amp) / (self.J / self.N)
        return m, need.clamp(0.0, 5.0) / 5.0

    def _obs(self) -> torch.Tensor:
        B, N = self.B, self.N
        base = super()._obs()
        u6 = base[:, : N * N_USER_FEATS_PROPAGATION].view(B, N, N_USER_FEATS_PROPAGATION)
        m, need = self._power_feats()
        u = torch.cat([u6, m.unsqueeze(-1), need.unsqueeze(-1)], dim=-1)
        return torch.cat([u.reshape(B, -1), base[:, N * N_USER_FEATS_PROPAGATION:]], dim=1)



@torch.no_grad()
def maxmin_sinr_policy(env: RISEnv, obs: torch.Tensor) -> torch.Tensor:
    """Classic max-min power rule: next chunk to the user with the lowest SINR."""
    sinr = torch.exp2(env.rate_hat) - 1.0
    mask = env.action_mask()[:, : env.N]
    return sinr.masked_fill(~mask, float("inf")).argmin(dim=1)


@torch.no_grad()
def coverage_greedy_policy(env: RISEnv, obs: torch.Tensor, margin_db: float = 1.0) -> torch.Tensor:
    """Min-cost coverage rule (estimated channel): give the next chunk to the
    uncovered user that needs the FEWEST chunks to reach r_min (+margin), as
    long as it can still make it with the chunks left; leftovers -> greedy.
    Received power grows ~ L^2, so finishing cheap users first beats spreading."""
    N = env.N
    mask = env.action_mask()[:, :N]
    cur = env.S_hat.diagonal(dim1=1, dim2=2).abs()
    req = torch.sqrt(env.gamma_min * 10.0 ** (margin_db / 10.0) * (1.0 + env.interf_hat))
    need = (req - cur).clamp_min(0.0) / env.chunk_amp
    left = float(env.J - env.t)
    cand = mask & (need > 0) & (need <= left)
    a = need.masked_fill(~cand, float("inf")).argmin(dim=1)
    return torch.where(cand.any(1), a, env.greedy_action())


@torch.no_grad()
def coverage_upper_bound(env: RISEnv, true_channel: bool = True) -> torch.Tensor:
    """(B,) optimistic number of users that CAN reach r_min in each drop.
    Relaxations (all favourable): no interference, each user may use the best
    chunks for itself (no chunk conflicts), own contributions add in amplitude.
    Respects min_chunks_per_user of the coverage guard.  Any policy <= this."""
    D = env.delta if true_channel else env.delta_hat
    own = D.diagonal(dim1=2, dim2=3).abs()
    cs = own.sort(dim=1, descending=True).values.cumsum(dim=1)
    J = env.J
    cost = (cs < math.sqrt(env.gamma_min)).sum(dim=1).float() + 1.0
    m = float(env.cfg.min_chunks_per_user) if env.cfg.coverage_guard else 0.0
    extra = (cost.clamp_min(m) - m).sort(dim=1).values.cumsum(dim=1)
    return ((env.N * m + extra) <= J).sum(dim=1).float()


BASELINES = {**_BASELINES_PROPAGATION, "maxmin_sinr": maxmin_sinr_policy,
             "coverage_greedy": coverage_greedy_policy}
