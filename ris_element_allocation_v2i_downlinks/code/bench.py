"""Shared helpers: loading trained policies, recording test drops and per-drop metrics.
"""
from __future__ import annotations

import math
from typing import Any, Callable, Dict, List, Tuple

import numpy as np
import torch
import yaml

from environment.ris_v2i_env import BASELINES, EnvConfig, RISEnv

NR_MAX_SE = 7.4063
PHASE_BITS = 3


def load_config(path: str, overrides: List[str] | None = None) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    for ov in overrides or []:
        key, val = ov.split("=", 1)
        node = cfg
        parts = key.split(".")
        for p in parts[:-1]:
            node = node.setdefault(p, {})
        node[parts[-1]] = yaml.safe_load(val)
    return cfg


Policy = Callable[[RISEnv, torch.Tensor], torch.Tensor]
RULES = ("round_robin", "randomNp1", "maxmin_sinr", "greedy_oracle", "coverage_greedy",
         "queue_cov_greedy", "rotate_cov_greedy", "sticky_cov_greedy", "matching")
RULE_KEY = {"randomNp1": "random(N+1)"}


def rule_policy(name: str) -> Policy:
    return BASELINES[RULE_KEY.get(name, name)]


def ckpt_policy(path: str, device: str) -> Policy:
    from agent.networks import AttnDQNAgent
    agent, ck = AttnDQNAgent.from_checkpoint(path, device)
    agent.online.eval()
    if ck.get("method") == "hybrid":
        from hybrid import hybrid_policy
        return hybrid_policy(agent, ck["hybrid_rule"])

    def pol(env, obs):
        return agent.act(obs, env.action_mask(), 0.0)
    return pol


@torch.no_grad()
def _objective(env, S: torch.Tensor, change: torch.Tensor, mode: str = "utility") -> torch.Tensor:
    """mode 'utility': training utility of complete allocations S (B,K,N,N) minus the change cost;
    mode 'sumrate': plain sum rate (estimated channel)."""
    rate, _ = env._metrics_S(S)
    if mode == "sumrate":
        return rate.sum(-1)
    _, _, U = env._utility(rate)
    return U - float(env.cfg.w_reconf) * change


@torch.no_grad()
def local_search(env, A0: torch.Tensor, sweeps: int = 3, mode: str = "utility") -> torch.Tensor:
    """Improve complete tile-owner vectors A0 (B,J) by single-tile moves on the
    ESTIMATED channel: for every tile try all U+1 owners and keep the best,
    while every user keeps at least one tile (coverage guard).  Same objective
    as the greedy rule (utility, minus the change cost) but over the whole frame."""
    B, J, N = env.B, env.J, env.N
    D = env.delta_hat
    A = A0.clone().long()
    eye = torch.eye(N + 1, N, device=D.device)
    S = torch.zeros(B, N, N, dtype=D.dtype, device=D.device)
    for c in range(J):
        own = A[:, c]
        oh = torch.nn.functional.one_hot(own.clamp(max=N - 1), N).to(D.dtype) * (own < N).unsqueeze(1)
        S = S + D[:, c] * oh.unsqueeze(1)
    cnt = torch.stack([(A == u).sum(1) for u in range(N)], 1)
    prev = env.prev_owner
    for _ in range(sweeps):
        moved = 0
        for c in range(J):
            k0 = A[:, c]
            oh0 = torch.nn.functional.one_hot(k0.clamp(max=N - 1), N).to(D.dtype) * (k0 < N).unsqueeze(1)
            S_minus = S - D[:, c] * oh0.unsqueeze(1)
            cand = S_minus.unsqueeze(1) + D[:, c].unsqueeze(1) * eye.to(D.dtype).view(1, N + 1, 1, N)
            kk = torch.arange(N + 1, device=D.device).view(1, -1)
            change = ((prev[:, c] >= 0).unsqueeze(1) & (kk != prev[:, c].unsqueeze(1))).float()
            obj = _objective(env, cand, change, mode)
            last = (k0 < N) & (cnt.gather(1, k0.clamp(max=N - 1).unsqueeze(1)).squeeze(1) <= 1)
            obj = torch.where(last.unsqueeze(1) & (kk != k0.unsqueeze(1)), torch.full_like(obj, -1e30), obj)
            best = obj.argmax(1)
            upd = best != k0
            if upd.any():
                moved += int(upd.sum())
                ohb = torch.nn.functional.one_hot(best.clamp(max=N - 1), N).to(D.dtype) * (best < N).unsqueeze(1)
                S = torch.where(upd.view(B, 1, 1), S_minus + D[:, c] * ohb.unsqueeze(1), S)
                dec = torch.nn.functional.one_hot(k0.clamp(max=N - 1), N) * ((k0 < N) & upd).unsqueeze(1)
                inc = torch.nn.functional.one_hot(best.clamp(max=N - 1), N) * ((best < N) & upd).unsqueeze(1)
                cnt = cnt - dec + inc
                A[:, c] = torch.where(upd, best, k0)
        if moved == 0:
            break
    return A


@torch.no_grad()
def play_frame(env, policy: Policy | None, upper: bool | str = False) -> None:
    obs = env.reset_episode()
    if not upper:
        done = False
        while not done:
            obs, _, done, _ = env.step(policy(env, obs))
        return
    done = False
    g = rule_policy("greedy_oracle")
    while not done:
        obs, _, done, _ = env.step(g(env, obs))
    A = local_search(env, env.actions.clone(), mode="sumrate" if upper == "sumrate" else "utility")
    obs = env.reset_episode()
    for c in range(env.J):
        obs, _, _, _ = env.step(A[:, c])


@torch.no_grad()
def record(env_cfg: EnvConfig, policy: Policy | None, seed: int, n_drops: int, device: str,
           upper: bool | str = False) -> Dict[str, np.ndarray]:
    """One full window (W frames) on n_drops drops of a given seed."""
    env = RISEnv(env_cfg, n_drops, device, seed)
    R, A, SPD, DST = [], [], [], []
    for _ in range(env.W):
        env.new_frame()
        play_frame(env, policy, upper)
        R.append(env.rate.float().cpu().numpy())
        A.append(env.actions.cpu().numpy().astype(np.int16))
        SPD.append(np.asarray(env.speed_kmh, np.float32))
        DST.append(np.asarray(env.d_ur, np.float32))
        env.end_frame()
    del env
    if torch.cuda.is_available():
        torch.cuda.empty_cache()
    return {"rate": np.stack(R), "act": np.stack(A), "speed": np.stack(SPD), "dist": np.stack(DST)}


def record_test(cfg: Dict[str, Any], env_cfg: EnvConfig, policy: Policy | None, device: str,
                upper: bool | str = False, n_drops: int | None = None) -> Dict[str, np.ndarray]:
    """All test drops, in chunks of 64 (seeds test_seed + k)."""
    ev = cfg["evaluation"]
    total = int(n_drops or ev["test_drops"])
    chunk = min(64, total)
    parts = [record(env_cfg, policy, int(ev["test_seed"]) + k, min(chunk, total - k * chunk), device, upper)
             for k in range(math.ceil(total / chunk))]
    return {key: np.concatenate([p[key] for p in parts], axis=1) for key in parts[0]}


def drop_metrics(rec: Dict[str, np.ndarray], env_cfg: EnvConfig) -> Dict[str, np.ndarray]:
    """Per-drop metrics (arrays of length n_drops)."""
    R, A = rec["rate"].astype(np.float64), rec["act"]
    F, B, N = R.shape
    share = 1.0 / N if env_cfg.access == "ofdma" else 1.0
    bw = env_cfg.bandwidth_mhz
    Rc = np.minimum(R, NR_MAX_SE)
    cov = R >= env_cfg.r_min - 1e-6
    tcov = cov.mean(0)
    sr = R.sum(2)
    jfi = sr ** 2 / np.maximum(N * (R ** 2).sum(2), 1e-12)
    chg = (A[1:] != A[:-1]).sum(2).mean(0) if F > 1 else np.zeros(B)
    map_bits = math.ceil(math.log2(N + 1))
    phase_kbps = env_cfg.M * PHASE_BITS / env_cfg.frame_ms
    p5 = np.percentile(R.transpose(1, 0, 2).reshape(B, -1), 5, axis=1)
    return {
        "sum_rate": sr.mean(0),
        "sum_rate_capped": Rc.sum(2).mean(0),
        "tput_mbps": sr.mean(0) * bw * share,
        "tput_capped_mbps": Rc.sum(2).mean(0) * bw * share,
        "system_se": sr.mean(0) * share,
        "jfi": jfi.mean(0),
        "p5_rate": p5,
        "covered": cov.sum(2).mean(0),
        "reliable": (tcov >= env_cfg.rho - 1e-6).sum(1).astype(np.float64),
        "never": (cov.sum(0) == 0).sum(1).astype(np.float64),
        "owner_changes": chg,
        "map_kbps": chg * map_bits / env_cfg.frame_ms,
        "total_ctrl_kbps": chg * map_bits / env_cfg.frame_ms + phase_kbps,
    }


METRICS = ("sum_rate", "sum_rate_capped", "tput_mbps", "tput_capped_mbps", "system_se", "jfi",
           "p5_rate", "covered", "reliable", "never", "owner_changes", "map_kbps", "total_ctrl_kbps")


def summary_line(m: Dict[str, np.ndarray]) -> str:
    return (f"R={m['sum_rate'].mean():7.2f} (capped {m['sum_rate_capped'].mean():7.2f})  "
            f"tput={m['tput_mbps'].mean():7.1f} Mbit/s  JFI={m['jfi'].mean():.3f}  "
            f"p5={m['p5_rate'].mean():.3f}  reliable={m['reliable'].mean():5.2f}  "
            f"never={m['never'].mean():4.2f}  chg={m['owner_changes'].mean():6.1f}")


T95 = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262}


def ci_seeds(values: List[float]) -> Tuple[float, float]:
    """Mean and 95% half-width (t-distribution) over independent training seeds."""
    v = np.asarray(values, float)
    if len(v) < 2:
        return float(v.mean()), float("nan")
    return float(v.mean()), float(T95.get(len(v) - 1, 1.96) * v.std(ddof=1) / math.sqrt(len(v)))


def ci_bootstrap(x: np.ndarray, n: int = 5000, seed: int = 0) -> Tuple[float, float]:
    """Mean and 95% half-width from a bootstrap over test drops."""
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(x), (n, len(x)))
    m = x[idx].mean(1)
    lo, hi = np.percentile(m, [2.5, 97.5])
    return float(x.mean()), float((hi - lo) / 2)


def paired_bootstrap(a: np.ndarray, b: np.ndarray, n: int = 5000, seed: int = 0) -> Tuple[float, float, float]:
    """Mean difference a-b over the same drops, 95% CI and two-sided p-value."""
    d = np.asarray(a, float) - np.asarray(b, float)
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(d), (n, len(d)))
    m = d[idx].mean(1)
    lo, hi = np.percentile(m, [2.5, 97.5])
    p = 2 * min((m <= 0).mean(), (m >= 0).mean())
    return float(d.mean()), float((hi - lo) / 2), float(max(p, 1.0 / n))
