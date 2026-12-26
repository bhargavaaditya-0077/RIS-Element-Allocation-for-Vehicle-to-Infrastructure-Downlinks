"""Hybrid policy: for every tile, a PPO policy chooses between the rule's proposal and the owner of the
previous frame.
"""
from __future__ import annotations

import torch

from environment.ris_v2i_env import BASELINES


def default_rule(cfg: dict, env_cfg) -> str:
    r = cfg.get("hybrid", {}).get("rule")
    if r:
        return str(r)
    return "greedy_oracle" if env_cfg.channel_model == "tang" else "coverage_greedy"


@torch.no_grad()
def restrict_mask(env, obs: torch.Tensor, mask: torch.Tensor, rule: str) -> torch.Tensor:
    """(B, A) bool: True only for the rule's proposal and (if allowed) last frame's owner."""
    B = mask.shape[0]
    prop = BASELINES[rule](env, obs).long().clamp(0, mask.shape[1] - 1)
    out = torch.zeros_like(mask)
    rows = torch.arange(B, device=mask.device)
    out[rows, prop] = True
    if env.t < env.J:
        prev = env.prev_owner[:, env.t]
        has = prev >= 0
        idx = prev.clamp(0, mask.shape[1] - 1)
        keep = has & mask.gather(1, idx.unsqueeze(1)).squeeze(1)
        out[rows[keep], idx[keep]] = True
    out &= mask
    empty = ~out.any(1)
    if empty.any():
        out[empty] = mask[empty]
    return out


def hybrid_policy(agent, rule: str):
    """Deterministic hybrid policy for evaluation: argmax of the network over the 2 options."""
    @torch.no_grad()
    def pol(env, obs):
        m = restrict_mask(env, obs, env.action_mask(), rule)
        return agent.act(obs, m, 0.0)
    return pol
