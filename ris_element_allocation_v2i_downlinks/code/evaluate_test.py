"""Evaluation of rules, search references and trained checkpoints on the 256 test drops.

    python evaluate_test.py --config configs/s3.yaml --out s3_test --rules --upper --ckpts "runs/s3/ppo_seed*"
-> results/<out>.npz with the per-drop metrics of every policy and seed.
"""
from __future__ import annotations

import argparse
import glob
import json
import re
import sys
import time
from pathlib import Path

import numpy as np
import torch

from bench import (METRICS, RULES, ckpt_policy, drop_metrics, load_config, record_test, rule_policy,
                   summary_line)
from environment.ris_v2i_env import EnvConfig


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--config", required=True)
    p.add_argument("--out", required=True, help="results/<out>.npz")
    p.add_argument("--ckpts", nargs="*", default=[], help="run-dir globs (best.pt inside)")
    p.add_argument("--rules", action="store_true")
    p.add_argument("--only-rules", nargs="*", default=None, help="subset of rules")
    p.add_argument("--upper", action="store_true", help="local-search references (utility and sum rate)")
    p.add_argument("--drops", type=int, default=None, help="override the number of test drops")
    p.add_argument("--set", nargs="*", default=[])
    p.add_argument("--ckpt-name", default="best.pt",
                   help="checkpoint file in <run>/checkpoints: best.pt (selection score) | best_return.pt (return)")
    a = p.parse_args()
    cfg = load_config(a.config, a.set)
    env_cfg = EnvConfig.from_yaml(cfg)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    jobs = []
    for pat in a.ckpts:
        for run in sorted(glob.glob(pat)):
            ck = Path(run) / "checkpoints" / a.ckpt_name
            if ck.exists() and re.search(r"_seed\d+$", Path(run).name):
                jobs.append((Path(run).name, ck))
    if a.rules:
        jobs += [(r, None) for r in (a.only_rules or list(RULES))]
    if a.upper:
        jobs += [("upper_ls", "UPPER"), ("upper_sumrate", "UPPER_SR")]
    n = a.drops or cfg["evaluation"]["test_drops"]
    print(f"[INFO] test evaluation  {cfg['scenario']['name']}  {n} drops x 20 frames  "
          f"seed {cfg['evaluation']['test_seed']}..  overrides={a.set or '-'}  policies={len(jobs)}")
    save, meta = {}, {"config": a.config, "overrides": a.set, "scenario": cfg["scenario"]["name"],
                      "drops": n, "labels": []}
    for label, src in jobs:
        t0 = time.time()
        if src in ("UPPER", "UPPER_SR"):
            rec = record_test(cfg, env_cfg, None, device, upper=("sumrate" if src == "UPPER_SR" else True), n_drops=n)
        elif src is None:
            rec = record_test(cfg, env_cfg, rule_policy(label), device, n_drops=n)
        else:
            rec = record_test(cfg, env_cfg, ckpt_policy(str(src), device), device, n_drops=n)
        m = drop_metrics(rec, env_cfg)
        for k in METRICS:
            save[f"{label}__{k}"] = m[k]
        save[f"{label}__rate"] = rec["rate"].astype(np.float16)
        save[f"{label}__act"] = rec["act"]
        if "speed" not in save:
            save["speed"], save["dist"] = rec["speed"], rec["dist"]
        meta["labels"].append(label)
        print(f"  {label:<20s} {summary_line(m)}   ({time.time() - t0:.0f} s)")
    out = Path("results") / f"{a.out}.npz"
    out.parent.mkdir(exist_ok=True)
    np.savez_compressed(out, meta=json.dumps(meta), **save)
    print(f"[OK] saved {out}")
    return 0


if __name__ == "__main__":
    from runlog import run as _runlog_run
    sys.exit(_runlog_run(main))
