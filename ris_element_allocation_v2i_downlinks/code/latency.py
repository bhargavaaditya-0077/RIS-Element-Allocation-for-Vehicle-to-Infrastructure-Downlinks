"""Decision latency and compute (multiply-accumulates, FLOPs, parameters) of the allocators.

    python latency.py --config configs/s3.yaml --ckpt runs/s3/ddqn15k_nowarm_seed1/checkpoints/best.pt
-> results/latency.json
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
import torch

from bench import ckpt_policy, load_config, rule_policy
from environment.ris_v2i_env import EnvConfig, RISEnv


def sync(dev):
    if dev == "cuda":
        torch.cuda.synchronize()


def time_frames(env_cfg, policy, dev, frames):
    env = RISEnv(env_cfg, 1, dev, 4242)
    out = []
    for f in range(frames + 3):
        env.new_frame()
        sync(dev)
        t0 = time.perf_counter()
        obs = env.reset_episode()
        done = False
        while not done:
            obs, _, done, _ = env.step(policy(env, obs))
        sync(dev)
        if f >= 3:
            out.append(time.perf_counter() - t0)
        env.end_frame()
    return np.asarray(out)


def state_dim(net) -> int:
    return net.N * net.Fu + net.G + (net.N ** 2 if net.edge is not None else 0)


def count_flops(net, dev) -> dict:
    """Exact MACs of one forward pass (batch 1): every linear layer via hooks + attention q.k and a.v."""
    macs = [0]

    def hook(m, inp, out):
        x = inp[0]
        macs[0] += int(x.numel() // x.shape[-1]) * m.in_features * m.out_features

    hs = [m.register_forward_hook(hook) for m in net.modules()
          if isinstance(m, torch.nn.Linear) or type(m).__name__ == "NoisyLinear"]
    x = torch.randn(1, state_dim(net), device=dev)
    with torch.inference_mode():
        net(x)
    for h in hs:
        h.remove()
    lin = macs[0]
    d = net.blocks[0].h * net.blocks[0].dh
    att = len(net.blocks) * 2 * net.N * net.N * d
    total = lin + att
    return {"macs_linear": lin, "macs_attention": att, "macs_total": total, "flops_total": 2 * total}


def time_batched(net, dev, batch, half, reps):
    x = torch.randn(batch, state_dim(net), device=dev)
    ctx = torch.autocast("cuda", dtype=torch.float16) if half else torch.autocast("cpu", enabled=False)
    with torch.inference_mode(), ctx:
        for _ in range(10):
            net(x)
        ts = []
        for _ in range(reps):
            sync(dev); t0 = time.perf_counter(); net(x); sync(dev)
            ts.append(time.perf_counter() - t0)
    return np.asarray(ts)


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--config", required=True)
    p.add_argument("--ckpt", required=True, help="learned network (DDQN / PPO)")
    p.add_argument("--hybrid-ckpt", default=None, help="hybrid checkpoint (network + rule)")
    p.add_argument("--frames", type=int, default=50)
    a = p.parse_args()
    cfg = load_config(a.config)
    env_cfg = EnvConfig.from_yaml(cfg)
    devs = ["cuda", "cpu"] if torch.cuda.is_available() else ["cpu"]
    res = {"frame_budget_ms": env_cfg.frame_ms, "decisions_per_frame": 128,
           "cpu": __import__("platform").processor() or "?", "torch_threads": torch.get_num_threads()}
    from agent.networks import AttnDQNAgent
    for dev in devs:
        fr = max(5, a.frames if dev == "cuda" else a.frames // 5)
        pols = [("network", ckpt_policy(a.ckpt, dev))]
        if a.hybrid_ckpt and Path(a.hybrid_ckpt).exists():
            pols.append(("hybrid", ckpt_policy(a.hybrid_ckpt, dev)))
        pols += [("coverage_greedy", rule_policy("coverage_greedy")), ("greedy", rule_policy("greedy_oracle")),
                 ("matching", rule_policy("matching"))]
        print(f"[1] frame latency on {dev} (one drop, 128 sequential decisions, budget 10 ms / 78 us)")
        for name, pol in pols:
            t = time_frames(env_cfg, pol, dev, fr) * 1e3
            res[f"{dev}_{name}_frame_ms_mean"] = float(t.mean())
            res[f"{dev}_{name}_frame_ms_p99"] = float(np.percentile(t, 99))
            res[f"{dev}_{name}_decision_us_mean"] = float(t.mean() / 128 * 1e3)
            print(f"  {dev:4s} {name:16s} frame {t.mean():8.2f} ms (p99 {np.percentile(t, 99):8.2f})  "
                  f"per decision {t.mean() / 128 * 1e3:8.1f} us")
        agent, _ = AttnDQNAgent.from_checkpoint(a.ckpt, dev)
        net = agent.online.eval()
        if dev == devs[0]:
            fl = count_flops(net, dev)
            res.update(fl)
            res["params"] = int(sum(q.numel() for q in net.parameters()))
            print(f"[2] one decision = one forward pass: {fl['macs_total'] / 1e6:.2f} M MACs = "
                  f"{fl['flops_total'] / 1e6:.2f} MFLOPs (attention {fl['macs_attention'] / 1e6:.2f} M MACs), "
                  f"params {res['params']}")
        print(f"[3] batched network inference on {dev} (inference_mode)")
        for half in ([False, True] if dev == "cuda" else [False]):
            for bsz in (1, 32, 256):
                t = time_batched(net, dev, bsz, half, 200 if dev == "cuda" else 20)
                key = f"{dev}_{'fp16' if half else 'fp32'}_b{bsz}"
                res[f"{key}_forward_us_mean"] = float(t.mean() * 1e6)
                res[f"{key}_us_per_decision"] = float(t.mean() * 1e6 / bsz)
                print(f"  {key:18s} forward {t.mean() * 1e6:9.1f} us  -> {t.mean() * 1e6 / bsz:8.2f} us per decision")
    res["gpu"] = torch.cuda.get_device_name(0) if torch.cuda.is_available() else "none"
    Path("results").mkdir(exist_ok=True)
    json.dump(res, open("results/latency.json", "w"), indent=2)
    print("[OK] saved results/latency.json")
    return 0


if __name__ == "__main__":
    from runlog import run as _runlog_run
    sys.exit(_runlog_run(main))
