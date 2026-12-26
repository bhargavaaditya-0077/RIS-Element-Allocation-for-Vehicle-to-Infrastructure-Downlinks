"""Frame returns G = U - omega_X N_chg of all policies, from the stored per-drop rates.

Also: kappa of the switching-penalty rule chosen on the validation drops, the change-cost sweeps and the paired
return differences -> results/return_analysis.md and results/return_analysis.json.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import numpy as np
import torch

from bench import ci_bootstrap, ci_seeds, load_config, paired_bootstrap
from environment.ris_v2i_env import EnvConfig, RISEnv

CFG = {"s1": "configs/s1.yaml", "s2": "configs/s2.yaml", "s3": "configs/s3.yaml"}


def bare_env(cfg_path: str, B: int, overrides=()) -> RISEnv:
    """An env object without channels: only what _utility() needs (cfg, sizes, queues, counters)."""
    ec = EnvConfig.from_yaml(load_config(cfg_path, list(overrides)))
    small = RISEnv(ec, 1, "cpu", 0)
    e = object.__new__(RISEnv)
    e.__dict__.update(cfg=ec, B=B, N=ec.N, W=int(ec.redrop_every), device=torch.device("cpu"),
                      gamma_min=small.gamma_min)
    del small
    return e


@torch.no_grad()
def frame_utility(env: RISEnv, rate: np.ndarray) -> np.ndarray:
    """rate (F,B,N) true rates of one window per drop -> (F,B) utility at the end of each frame,
    with queues / counters replayed as in end_frame()."""
    F, B, N = rate.shape
    c = env.cfg
    env.Q = torch.zeros(B, N); env.cov_cnt = torch.zeros(B, N); env.n_frames = 0
    out = np.zeros((F, B))
    for f in range(F):
        r = torch.as_tensor(rate[f], dtype=torch.float32)
        out[f] = env._utility(r)[2].numpy()
        cov = (r >= c.r_min - 1e-6).float()
        env.Q = (env.Q + c.rho - cov).clamp(0.0, c.queue_max)
        env.cov_cnt += cov
        env.n_frames += 1
    return out


def labs_of(labels, g):
    return [l for l in labels if l == g or re.fullmatch(re.escape(g) + r"_seed\d+", l)]


def groups(labels):
    return sorted({re.sub(r"_seed\d+$", "", l) for l in labels})


def ret_per_drop(d, lab, env, wx):
    R = d[f"{lab}__rate"].astype(np.float32)
    A = d[f"{lab}__act"]
    U = frame_utility(env, R)
    chg = np.zeros(U.shape)
    chg[1:] = (A[1:] != A[:-1]).sum(-1)
    return (U - wx * chg).mean(0)


def ci_group(per):
    return ci_seeds([p.mean() for p in per]) if len(per) > 1 else ci_bootstrap(per[0])


def main() -> int:
    out, md = {}, ["# Return analysis (from the stored per-drop test rates)\n"]
    jobs = [("s1_test", "s1", 0.0), ("s2_test", "s2", 0.5), ("s3_test", "s3", 0.5)]
    for name, sc, wx in jobs:
        d = np.load(f"results/{name}.npz", allow_pickle=True)
        labels = json.loads(str(d["meta"]))["labels"]
        env = bare_env(CFG[sc], d[f"{labels[0]}__rate"].shape[1])
        res = {}
        for g in groups(labels):
            per = [ret_per_drop(d, l, env, wx) for l in labs_of(labels, g)]
            res[g] = list(ci_group(per))
        out[f"return_{name}"] = {"omega_X": wx, **res}
        md.append(f"\n## Mean frame return G = U - {wx} N_chg, {name}\n")
        md += [f"- {g}: {m:.2f} ± {h:.2f}" for g, (m, h) in sorted(res.items(), key=lambda kv: -kv[1][0])]
    dc = np.load("results/s2_costsweep.npz", allow_pickle=True)
    ds = np.load("results/s2_test.npz", allow_pickle=True)
    lc = json.loads(str(dc["meta"]))["labels"]
    ls_ = json.loads(str(ds["meta"]))["labels"]
    env = bare_env(CFG["s2"], dc[f"{lc[0]}__rate"].shape[1])
    sweep = {}
    for wx in (0.0, 0.25, 0.5, 1.0, 2.0):
        row = {}
        for src, labels, gs in ((dc, lc, groups(lc)),
                                (ds, ls_, ["ppo", "sticky_cov_greedy", "coverage_greedy", "greedy_oracle", "il",
                                           "hybrid", "ddqn15k", "ddqn15k_nowarm", "rainbow", "matching", "upper_ls"])):
            for g in gs:
                per = [ret_per_drop(src, l, env, wx) for l in labs_of(labels, g)]
                row[g] = list(ci_group(per))
        sweep[str(wx)] = row
    out["return_s2_sweep"] = sweep
    md.append("\n## S2 cost sweep: mean frame return at each omega_X (PPO trained at that omega vs best rule)\n")
    tag = {0.0: "ppo_wx0", 0.25: "ppo_wx0p25", 0.5: "ppo", 1.0: "ppo_wx1", 2.0: "ppo_wx2"}
    for wx, row in sweep.items():
        rules = {g: v for g, v in row.items() if g.startswith("greedy") or g in ("sticky_cov_greedy", "coverage_greedy", "matching")}
        br = max(rules, key=lambda g: rules[g][0])
        p = row[tag[float(wx)]]
        md.append(f"- omega_X={wx}: PPO(trained at it) {p[0]:.2f} ± {p[1]:.2f} | best rule {br} {rules[br][0]:.2f} | "
                  f"local search {row['upper_ls'][0]:.2f}")
    for name, sc, wx in (("s1_extra", "s1", 0.0), ("s2_extra", "s2", 0.5), ("s3_extra", "s3", 0.5),
                         ("s3_switch", "s3", 0.5), ("s2_retsel", "s2", 0.5), ("s2_scoresel", "s2", 0.5),
                         ("s3_retsel", "s3", 0.5), ("s3_scoresel", "s3", 0.5)):
        if not Path(f"results/{name}.npz").exists():
            continue
        d = np.load(f"results/{name}.npz", allow_pickle=True)
        labels = json.loads(str(d["meta"]))["labels"]
        env = bare_env(CFG[sc], d[f"{labels[0]}__rate"].shape[1])
        res = {g: list(ci_group([ret_per_drop(d, l, env, wx) for l in labs_of(labels, g)])) for g in groups(labels)}
        out[f"return_{name}"] = {"omega_X": wx, **res}
        md.append(f"\n## Mean frame return G = U - {wx} N_chg, {name}\n")
        md += [f"- {g}: {m:.2f} ± {h:.2f}" for g, (m, h) in sorted(res.items(), key=lambda kv: -kv[1][0])]
    sel = {}
    for sc, test_file in (("s2", "s2_costsweep"), ("s3", "s3_switch")):
        vf = Path(f"results/{sc}_val_kappa.npz")
        if not (vf.exists() and Path(f"results/{test_file}.npz").exists()):
            continue
        dv = np.load(vf, allow_pickle=True)
        dt = np.load(f"results/{test_file}.npz", allow_pickle=True)
        lv = json.loads(str(dv["meta"]))["labels"]
        envv = bare_env(CFG[sc], dv[f"{lv[0]}__rate"].shape[1])
        envt = bare_env(CFG[sc], dt[f"{json.loads(str(dt['meta']))['labels'][0]}__rate"].shape[1])
        fam = [l for l in lv if l.startswith("greedy_sw")]
        sel[sc] = {}
        md.append(f"\n## kappa chosen on the 64 validation drops ({sc}), test return of the chosen kappa\n")
        for wx in (0.0, 0.25, 0.5, 1.0, 2.0):
            val = {l: float(ret_per_drop(dv, l, envv, wx).mean()) for l in fam}
            best = max(val, key=val.get)
            tst = list(ci_bootstrap(ret_per_drop(dt, best, envt, wx)))
            sel[sc][str(wx)] = {"kappa": best, "val_return": val[best], "test_return": tst, "val_all": val}
            md.append(f"- omega_X={wx}: best on validation {best} (G_val {val[best]:.2f}) -> test G {tst[0]:.2f} ± {tst[1]:.2f}")
    out["kappa_validation"] = sel
    pairs = [("s1", 0.0, ("s1_extra", "ppo_scratch"), ("s1_test", "greedy_oracle")),
             ("s1", 0.0, ("s1_extra", "ppo"), ("s1_test", "greedy_oracle")),
             ("s2", 0.5, ("s2_extra", "ppo_scratch"), ("s2_costsweep", "greedy_sw4")),
             ("s2", 0.5, ("s2_test", "hybrid"), ("s2_costsweep", "greedy_sw4")),
             ("s2", 0.5, ("s2_extra", "rainbow"), ("s2_costsweep", "greedy_sw4")),
             ("s2", 0.5, ("s2_extra", "ppo_scratch"), ("s2_extra", "rainbow")),
             ("s3", 0.5, ("s3_extra", "ppo_scratch"), ("s3_extra", "matching")),
             ("s3", 0.5, ("s3_extra", "ppo_scratch"), ("s3_switch", "greedy_sw1")),
             ("s3", 0.5, ("s3_extra", "ppo_scratch"), ("s3_extra", "rainbow")),
             ("s3", 0.5, ("s3_test", "hybrid"), ("s3_switch", "greedy_sw1"))]
    rp = []
    md.append("\n## Paired return differences (A minus B, same test drops, bootstrap 95% CI)\n")
    cache = {}
    for sc, wx, (fa, ga), (fb, gb) in pairs:
        if not all(Path(f"results/{f}.npz").exists() for f in (fa, fb)):
            continue
        vals = []
        for f, g in ((fa, ga), (fb, gb)):
            if (f, g, wx) not in cache:
                d = cache.setdefault(f, np.load(f"results/{f}.npz", allow_pickle=True))
                labels = json.loads(str(d["meta"]))["labels"]
                env = bare_env(CFG[sc], d[f"{labels[0]}__rate"].shape[1])
                cache[(f, g, wx)] = np.mean([ret_per_drop(d, l, env, wx) for l in labs_of(labels, g)], 0)
            vals.append(cache[(f, g, wx)])
        dm, hw, pv = paired_bootstrap(vals[0], vals[1])
        rp.append({"scenario": sc, "A": ga, "B": gb, "diff": dm, "hw": hw, "p": pv})
        md.append(f"- {sc}: {ga} - {gb}: {dm:+.2f} ± {hw:.2f} (p = {pv:.4f})")
    out["return_pairs"] = rp
    if Path("results/s3_wsweep.npz").exists():
        cache2 = {}

        def per_drop(f, g, wx):
            if (f, g, wx) not in cache2:
                d = cache2.setdefault(f, np.load(f"results/{f}.npz", allow_pickle=True))
                labels = json.loads(str(d["meta"]))["labels"]
                env = bare_env(CFG["s3"], d[f"{labels[0]}__rate"].shape[1])
                cache2[(f, g, wx)] = [ret_per_drop(d, l, env, wx) for l in labs_of(labels, g)]
            return cache2[(f, g, wx)]
        sweep3 = {}
        md.append("\n## S3 change-cost sweep (return-selected PPO, kappa chosen on validation at each omega_X)\n")
        tags = {0.0: "0", 0.25: "0p25", 1.0: "1", 2.0: "2"}
        for wx in (0.0, 0.25, 0.5, 1.0, 2.0):
            row = {}
            for g in ("ppo", "ppo_scratch"):
                f, gg = ("s3_retsel", g + "_rs") if wx == 0.5 else ("s3_wsweep", f"{g}_wx{tags[wx]}")
                row[g] = list(ci_group(per_drop(f, gg, wx)))
            mf = "s3_test" if wx == 0.5 else f"s3_matching_wx{tags[wx]}"
            row["matching"] = list(ci_group(per_drop(mf, "matching", wx)))
            for g in ("round_robin", "greedy_oracle", "coverage_greedy", "sticky_cov_greedy"):
                row[g] = list(ci_group(per_drop("s3_test", g, wx)))
            ks = sel.get("s3", {}).get(str(wx))
            if ks:
                row["kappa"] = ks["test_return"]
                row["kappa_name"] = ks["kappa"]
            lrn = max(("ppo", "ppo_scratch"), key=lambda g: row[g][0])
            rules = {g: row[g][0] for g in ("matching", "round_robin", "greedy_oracle", "coverage_greedy",
                                            "sticky_cov_greedy")}
            br = max(rules, key=rules.get)
            fl, gl = ("s3_retsel", lrn + "_rs") if wx == 0.5 else ("s3_wsweep", f"{lrn}_wx{tags[wx]}")
            fb = mf if br == "matching" else "s3_test"
            a = np.mean(per_drop(fl, gl, wx), 0)
            b = np.mean(per_drop(fb, br, wx), 0)
            dm, hw, pv = paired_bootstrap(a, b)
            row["best_learner_minus_best_fixed_rule"] = {"learner": lrn, "rule": br, "diff": dm, "hw": hw, "p": pv}
            sweep3[str(wx)] = row
            md.append(f"- omega_X={wx}: " + "  ".join(f"{g}={v[0]:.1f}" for g, v in row.items() if isinstance(v, list))
                      + f"  | {lrn} - {br}: {dm:+.2f} ± {hw:.2f} (p={pv:.4f})")
        out["return_s3_sweep"] = sweep3
    sens = {}
    md.append("\n## Reliable users for other thresholds (R_th bit/s/Hz, eta), S2 and S3\n")
    for name in ("s2_test", "s3_test"):
        d = np.load(f"results/{name}.npz", allow_pickle=True)
        labels = json.loads(str(d["meta"]))["labels"]
        res = {}
        for g in ("ppo", "sticky_cov_greedy", "coverage_greedy", "greedy_oracle", "il", "hybrid", "ddqn15k",
                  "ddqn15k_nowarm", "matching"):
            L = labs_of(labels, g)
            if not L:
                continue
            for rth in (0.25, 0.5, 1.0):
                for eta in (0.5, 0.7, 0.9):
                    per = [((d[f"{l}__rate"].astype(np.float32) >= rth - 1e-6).mean(0) >= eta - 1e-6).sum(-1)
                           .astype(float) for l in L]
                    res[f"{g}|{rth}|{eta}"] = list(ci_group(per))
        sens[name] = res
        md.append(f"\n### {name}\n")
        md.append("| policy | " + " | ".join(f"R_th {r}, eta {e}" for r in (0.25, 0.5, 1.0) for e in (0.5, 0.7, 0.9)) + " |")
        md.append("|---|" + "---|" * 9)
        for g in sorted({k.split("|")[0] for k in res}):
            md.append(f"| {g} | " + " | ".join(f"{res[f'{g}|{r}|{e}'][0]:.1f}" for r in (0.25, 0.5, 1.0)
                                                for e in (0.5, 0.7, 0.9)) + " |")
    out["threshold_sensitivity"] = sens
    Path("results/return_analysis.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    Path("results/return_analysis.md").write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))
    print("\n[OK] results/return_analysis.json, results/return_analysis.md")
    return 0


if __name__ == "__main__":
    from runlog import run as _runlog_run
    sys.exit(_runlog_run(main))
