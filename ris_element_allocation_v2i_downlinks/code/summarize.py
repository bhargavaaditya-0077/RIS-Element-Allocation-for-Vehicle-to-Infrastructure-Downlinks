"""Result tables with 95% confidence intervals and paired statistical tests.

Paired bootstrap of the differences, TOST equivalence tests (margins: 2% of the sum rate, 0.3 reliable users,
2 owner changes) and the Holm correction -> results/summary.md and results/summary.json.
"""
from __future__ import annotations

import glob
import json
import math
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

from bench import METRICS, ci_bootstrap, ci_seeds, paired_bootstrap

SHOW = ("sum_rate", "sum_rate_capped", "tput_capped_mbps", "jfi", "p5_rate", "reliable", "never",
        "owner_changes", "total_ctrl_kbps")
REFS = ("hybrid", "ppo", "ppo_scratch", "rainbow", "ddqn15k_nowarm", "ddqn15k")
TEST_METRICS = ("sum_rate", "reliable", "owner_changes")
HIGHER_BETTER = {"sum_rate": True, "reliable": True, "owner_changes": False}
MARGIN_ABS = {"reliable": 0.3, "owner_changes": 2.0}
MARGIN_REL = {"sum_rate": 0.02}
ALPHA = 0.05


def boot_diff(a: np.ndarray, b: np.ndarray, n: int = 5000, seed: int = 0) -> np.ndarray:
    d = np.asarray(a, float) - np.asarray(b, float)
    idx = np.random.default_rng(seed).integers(0, len(d), (n, len(d)))
    return d[idx].mean(1)


def holm(pvals):
    """Holm-Bonferroni adjusted p-values (same order as the input)."""
    p = np.asarray(pvals, float)
    m = len(p)
    order = np.argsort(p)
    adj = np.empty(m)
    run = 0.0
    for r, i in enumerate(order):
        run = max(run, (m - r) * p[i])
        adj[i] = min(1.0, run)
    return adj


def st_tests(per_drop: dict, n_boot: int = 5000):
    """All reference-vs-policy tests of one file -> list of dict rows (Holm-adjusted)."""
    rows = []
    for ref in [r for r in REFS if r in per_drop]:
        for g in per_drop:
            if g == ref:
                continue
            for k in TEST_METRICS:
                a, b = per_drop[ref][k], per_drop[g][k]
                m = boot_diff(a, b, n_boot)
                d = float(np.mean(a) - np.mean(b))
                lo, hi = np.percentile(m, [2.5, 97.5])
                se = max(float(m.std(ddof=1)), 1e-12)
                delta = MARGIN_ABS.get(k, MARGIN_REL.get(k, 0.0) * abs(float(np.mean(a))))
                p_diff = math.erfc(abs(d) / se / math.sqrt(2.0))
                p_lo = 0.5 * math.erfc((d + delta) / se / math.sqrt(2.0))
                p_hi = 0.5 * math.erfc((delta - d) / se / math.sqrt(2.0))
                p_tost = max(p_lo, p_hi)
                rows.append({"ref": ref, "policy": g, "metric": k, "diff": d, "lo": float(lo), "hi": float(hi),
                             "margin": float(delta), "p_diff": float(p_diff), "p_tost": float(p_tost)})
    if rows:
        for key in ("p_diff", "p_tost"):
            adj = holm([r[key] for r in rows])
            for r, v in zip(rows, adj):
                r[key + "_holm"] = float(v)
        for r in rows:
            if r["p_diff_holm"] < ALPHA:
                good = (r["diff"] > 0) == HIGHER_BETTER[r["metric"]]
                r["verdict"] = "better" if good else "worse"
            elif r["p_tost_holm"] < ALPHA:
                r["verdict"] = "equivalent"
            else:
                r["verdict"] = "inconclusive"
    return rows


def group(labels):
    g = defaultdict(list)
    for lb in labels:
        m = re.match(r"(.+)_seed(\d+)$", lb)
        g[m.group(1) if m else lb].append(lb)
    return g


def main() -> int:
    out_md, out_js = [], {}
    for f in sorted(glob.glob("results/*.npz")):
        if Path(f).stem.startswith(("mini", "devchk")):
            continue
        d = np.load(f, allow_pickle=True)
        meta = json.loads(str(d["meta"]))
        name = Path(f).stem
        groups = group(meta["labels"])
        out_md.append(f"\n## {name}  ({meta['scenario']}, {meta['drops']} test drops, overrides: "
                      f"{' '.join(meta['overrides']) or '-'})\n")
        out_md.append("| policy | n | " + " | ".join(SHOW) + " |")
        out_md.append("|---|---|" + "---|" * len(SHOW))
        js = {}
        per_drop = {}
        for g, labs in groups.items():
            row, jrow = [], {}
            for k in SHOW:
                arrs = [d[f"{lb}__{k}"].astype(float) for lb in labs]
                if len(labs) > 1:
                    mean, hw = ci_seeds([a.mean() for a in arrs])
                else:
                    mean, hw = ci_bootstrap(arrs[0])
                row.append(f"{mean:.2f} ± {hw:.2f}" if np.isfinite(hw) else f"{mean:.2f}")
                jrow[k] = [mean, hw]
            for k in METRICS:
                per_drop.setdefault(g, {})[k] = np.mean([d[f"{lb}__{k}"].astype(float) for lb in labs], 0)
            out_md.append(f"| {g} | {len(labs)} | " + " | ".join(row) + " |")
            js[g] = {"n": len(labs), **jrow}
        if "ddqn" in per_drop:
            out_md.append("\nPaired bootstrap, DDQN minus policy (same drops): difference ± 95% CI (p)\n")
            out_md.append("| policy | sum_rate | reliable | owner_changes |")
            out_md.append("|---|---|---|---|")
            for g in per_drop:
                if g == "ddqn":
                    continue
                cells = []
                for k in ("sum_rate", "reliable", "owner_changes"):
                    dm, hw, pv = paired_bootstrap(per_drop["ddqn"][k], per_drop[g][k])
                    cells.append(f"{dm:+.2f} ± {hw:.2f} (p={pv:.3f})")
                    js.setdefault(g, {})[f"ddqn_minus_{k}"] = [dm, hw, pv]
                out_md.append(f"| {g} | " + " | ".join(cells) + " |")
        rows = st_tests(per_drop)
        if rows:
            out_md.append(f"\nST: reference minus policy on the same drops, 95% CI; Holm-corrected over the "
                          f"{len(rows)} tests of this file (difference and TOST families); margins: sum rate "
                          f"±2 % of the reference, reliable ±0.3, owner changes ±2. Verdict = reference is "
                          f"better / worse / equivalent / inconclusive.\n")
            out_md.append("| reference | policy | metric | diff [95% CI] | margin | p diff (Holm) | p TOST (Holm) | verdict |")
            out_md.append("|---|---|---|---|---|---|---|---|")
            for r in rows:
                out_md.append(f"| {r['ref']} | {r['policy']} | {r['metric']} | {r['diff']:+.2f} "
                              f"[{r['lo']:+.2f}, {r['hi']:+.2f}] | ±{r['margin']:.2f} | {r['p_diff_holm']:.3f} | "
                              f"{r['p_tost_holm']:.3f} | {r['verdict']} |")
            js["_st_tests"] = rows
        out_js[name] = js
    lat = Path("results/latency.json")
    if lat.exists():
        L = json.load(open(lat))
        out_md.append("\n## latency (one drop, 128 decisions per frame, budget 10 ms)\n")
        for k, v in L.items():
            out_md.append(f"- {k}: {v:.2f}" if isinstance(v, float) else f"- {k}: {v}")
        out_js["latency"] = L
    txt = "\n".join(out_md)
    Path("results/summary.md").write_text(txt, encoding="utf-8")
    json.dump(out_js, open("results/summary.json", "w"), indent=2)
    print(txt)
    print("\n[OK] results/summary.md, results/summary.json")
    return 0


if __name__ == "__main__":
    from runlog import run as _runlog_run
    sys.exit(_runlog_run(main))
