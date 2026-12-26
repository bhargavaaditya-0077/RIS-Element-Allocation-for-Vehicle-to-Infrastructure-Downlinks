"""Every training run and evaluation of the paper, with its exact command.

Each job has an ID, a command (script + arguments, run from this folder) and the file that marks it as finished.
Training runs write to runs/<scenario>/<policy>_seed<k>/, evaluations to results/<name>.npz.

    python -c "from jobs import JOBS; print(JOBS['PW01'])"
    python run_queue.py --jobs PW01-PW30 --parallel 2

    from jobs import JOBS, select
    select("PW01-PW10,E01")  ->  ["PW01", ..., "PW10", "E01"]
"""
from __future__ import annotations

import re
from typing import Dict, List

JOBS: Dict[str, Dict] = {}
SCEN = (1, 2, 3)
SEEDS = range(1, 11)


def _add(rid: str, script: str, args: str, run_dir: str, kind: str) -> None:
    JOBS[rid] = {"cmd": [script] + args.split() + ["--run-dir", run_dir], "run_dir": run_dir, "kind": kind,
                 "done": f"{run_dir}/summary.json", "after": [], "exclusive": False}


def _add_task(rid: str, script: str, args: list, done: str, after=(), exclusive: bool = False) -> None:
    """Evaluation / analysis job: finished when <done> exists; starts after the jobs in <after>;
    exclusive = runs alone (latency timing, tables)."""
    JOBS[rid] = {"cmd": [script] + list(args), "run_dir": None, "kind": "eval", "done": done,
                 "after": list(after), "exclusive": exclusive}


def _group(prefix: str, items) -> List[str]:
    """items: (script, args, run_dir, kind) -> IDs prefix01, prefix02, ..."""
    ids = []
    for i, (script, args, run_dir, kind) in enumerate(items, start=1):
        rid = f"{prefix}{i:02d}"
        _add(rid, script, args, run_dir, kind)
        ids.append(rid)
    return ids


SCRATCH_PPO = "--set training.init_ckpt=null"
RAINBOW = "--init-ckpt none --set agent.arch=noisy agent.per=true agent.epsilon_start=0 agent.epsilon_end=0"

# ---------------------------------------------------------------- learners of the main comparison (Section 4)
DQ = _group("DQ", [("train.py", f"--config configs/s{s}.yaml --episodes 15008 --seed {k}",
                    f"runs/s{s}/ddqn15k_seed{k}", "ddqn") for s in SCEN for k in SEEDS])
DS = _group("DS", [("train.py", f"--config configs/s{s}.yaml --seed {k}",
                    f"runs/s{s}/ddqn5k_seed{k}", "ddqn") for s in SCEN for k in range(1, 6)])
DN = _group("DN", [("train.py", f"--config configs/s{s}.yaml --episodes 15008 --seed {k} --init-ckpt none",
                    f"runs/s{s}/ddqn15k_nowarm_seed{k}", "ddqn") for s in (2, 3) for k in range(1, 6)])
RB = _group("RB", [("train.py", f"--config configs/s{s}.yaml --episodes 15008 --seed {k} {RAINBOW}",
                    f"runs/s{s}/rainbow_seed{k}", "ddqn")
                   for s in SCEN for k in (range(1, 6) if s == 1 else SEEDS)])
PW = _group("PW", [("train_ppo.py", f"--config configs/s{s}.yaml --seed {k}", f"runs/s{s}/ppo_seed{k}", "ppo")
                   for s in SCEN for k in SEEDS])
PS = _group("PS", [("train_ppo.py", f"--config configs/s{s}.yaml --seed {k} {SCRATCH_PPO}",
                    f"runs/s{s}/ppo_scratch_seed{k}", "ppo") for s in SCEN for k in SEEDS])
IL = _group("IL", [("train_il.py", f"--config configs/s{s}.yaml --seed {k}", f"runs/s{s}/il_seed{k}", "il")
                   for s in SCEN for k in SEEDS])
HY = _group("HY", [("train_ppo.py", f"--config configs/s{s}.yaml --seed {k} --hybrid", f"runs/s{s}/hybrid_seed{k}", "ppo")
                   for s in SCEN for k in range(1, 6)])

# ---------------------------------------------------------------- equal tuning effort (Scenario 2, Section 4.1)
TU = _group("TU", [
    ("train.py", "--config configs/s2.yaml --episodes 15008 --seed 1 --set agent.learning_rate=0.0001", "runs/s2/tune_ddqn_lr1e-4_seed1", "ddqn"),
    ("train.py", "--config configs/s2.yaml --episodes 15008 --seed 1 --set agent.learning_rate=0.0005", "runs/s2/tune_ddqn_lr5e-4_seed1", "ddqn"),
    ("train.py", "--config configs/s2.yaml --episodes 15008 --seed 1 --set agent.epsilon_start=0.3", "runs/s2/tune_ddqn_eps03_seed1", "ddqn"),
    ("train_ppo.py", "--config configs/s2.yaml --seed 1 --set ppo.learning_rate=0.00003", "runs/s2/tune_ppo_lr3e-5_seed1", "ppo"),
    ("train_ppo.py", "--config configs/s2.yaml --seed 1 --set ppo.learning_rate=0.0003", "runs/s2/tune_ppo_lr3e-4_seed1", "ppo"),
    ("train_ppo.py", "--config configs/s2.yaml --seed 1 --set ppo.entropy=0.003", "runs/s2/tune_ppo_ent003_seed1", "ppo"),
    ("train_il.py", "--config configs/s2.yaml --seed 1 --set imitation.learning_rate=0.0001", "runs/s2/tune_il_lr1e-4_seed1", "il"),
    ("train_il.py", "--config configs/s2.yaml --seed 1 --set imitation.learning_rate=0.0005", "runs/s2/tune_il_lr5e-4_seed1", "il"),
    ("train_il.py", "--config configs/s2.yaml --seed 1 --set imitation.dagger_frac=0.25", "runs/s2/tune_il_dag025_seed1", "il")])

# ---------------------------------------------------------------- warm-started DDQN and the change cost (Section 4.9)
DG = _group("DG", [
    ("train.py", "--config configs/s2.yaml --seed 1 --init-ckpt none --set agent.arch=mlp", "runs/s2/diag_mlp_seed1", "ddqn"),
    ("train.py", "--config configs/s2.yaml --seed 1 --set agent.n_step=32", "runs/s2/diag_nstep32_seed1", "ddqn"),
    ("train.py", "--config configs/s2.yaml --seed 1 --set agent.n_step=128", "runs/s2/diag_nstep128_seed1", "ddqn")]
    + [("train.py", f"--config configs/s2.yaml --seed {k} --init-ckpt none", f"runs/s2/diag_nowarm_seed{k}", "ddqn")
       for k in range(1, 4)]
    + [("train.py", f"--config configs/s2.yaml --seed {k} --set training.init_mode={mode}", f"runs/s2/{name}_seed{k}", "ddqn")
       for mode, name in (("reset_heads", "diag_resetheads"), ("shrink_perturb", "diag_shrinkperturb"))
       for k in range(1, 4)])

# ---------------------------------------------------------------- checkpoints selected by return (Section 4.5)
RS_OF = {2: [], 3: []}
for pre, script, extra, name in (("SP", "train_ppo.py", "", "ppo_rs"), ("SQ", "train_ppo.py", SCRATCH_PPO, "ppo_scratch_rs"),
                                 ("SH", "train_ppo.py", "--hybrid", "hybrid_rs"), ("SI", "train_il.py", "", "il_rs")):
    ids = _group(pre, [(script, f"--config configs/s{s}.yaml --seed {k} {extra}".strip(), f"runs/s{s}/{name}_seed{k}",
                        "il" if pre == "SI" else "ppo") for s in (2, 3) for k in range(1, 6)])
    RS_OF[2] += ids[:5]
    RS_OF[3] += ids[5:]

# ---------------------------------------------------------------- change-cost sweeps (Sections 4.6 and 4.7)
WX = {"0": 0.0, "0p25": 0.25, "1": 1.0, "2": 2.0}
K2 = _group("K", [("train_ppo.py", f"--config configs/s2.yaml --seed {k} --set reconfiguration.w_reconf={wx}",
                   f"runs/s2_wx/ppo_wx{tag}_seed{k}", "ppo") for tag, wx in WX.items() for k in range(1, 4)])
W3 = _group("WS", [("train_ppo.py", f"--config configs/s3.yaml --seed {k} --set reconfiguration.w_reconf={wx}",
                    f"runs/s3_wx/ppo_wx{tag}_seed{k}", "ppo") for tag, wx in WX.items() for k in range(1, 4)])
W3 += _group("WT", [("train_ppo.py", f"--config configs/s3.yaml --seed {k} --set reconfiguration.w_reconf={wx} training.init_ckpt=null",
                     f"runs/s3_wx/ppo_scratch_wx{tag}_seed{k}", "ppo") for tag, wx in WX.items() for k in range(1, 4)])

# ---------------------------------------------------------------- channel knowledge (Section 4.10)
QP = _group("Q", [("train_ppo.py", f"--config configs/s{s}.yaml --seed {k} --set alignment.csi=position",
                   f"runs/s{s}/ppo_pos_seed{k}", "ppo") for s in SCEN for k in range(1, 4)])

# ---------------------------------------------------------------- causes of the differences between scenarios (Section 4.11)
XS = {"x1": "physical.access=same_resource", "x2": "reconfiguration.w_reconf=0", "x3": "reconfiguration.w_reconf=2"}
XR = _group("X", [(script, f"--config configs/s3.yaml {ep}--seed 1 --set {ov}", f"runs/{x}/{name}_seed1", kind)
                  for x, ov in XS.items()
                  for script, ep, name, kind in (("train.py", "--episodes 15008 ", "ddqn15k", "ddqn"),
                                                 ("train_ppo.py", "", "ppo", "ppo"))])

# ---------------------------------------------------------------- sensitivity and generalisation (Section 4.12)
SENS = {"n10": "system.N=10", "n20": "system.N=20", "t64": "env.chunk_size=64", "t256": "env.chunk_size=16"}
US = _group("U", [("train_ppo.py", f"--config configs/s2.yaml --seed {k} --set {ov}", f"runs/sens/ppo_{tag}_seed{k}", "ppo")
                  for tag, ov in SENS.items() for k in range(1, 4)])
SPEED = {"ped": "mobility.speed_kmh_min=2 mobility.speed_kmh_max=10",
         "veh": "mobility.speed_kmh_min=60 mobility.speed_kmh_max=120"}
GS = _group("G", [("train_ppo.py", f"--config configs/s2.yaml --seed {k} --set {ov}", f"runs/speed/ppo_{tag}_seed{k}", "ppo")
                  for tag, ov in SPEED.items() for k in range(1, 4)])

# ================================================================ evaluations on the 256 test drops
LEARNED = ("ddqn5k", "ddqn15k", "ddqn15k_nowarm", "ppo", "il", "hybrid", "rainbow")
RULES4 = ["coverage_greedy", "sticky_cov_greedy", "greedy_oracle", "matching"]
SW = [f"greedy_sw{k}" for k in ("0p25", "0p5", "1", "2", "4", "8")]


def _of(ids, s, per=10):
    """IDs of scenario s in a group ordered scenario-major with <per> runs per scenario."""
    return ids[(s - 1) * per: s * per]


EVAL = []
for s in SCEN:
    rb = [r for r in RB if JOBS[r]["run_dir"].startswith(f"runs/s{s}/")]
    dn = [r for r in DN if JOBS[r]["run_dir"].startswith(f"runs/s{s}/")]
    main = _of(DQ, s) + _of(PW, s) + _of(IL, s) + _of(HY, s, 5) + _of(DS, s, 5) + dn + rb
    _add_task(f"E{s:02d}", "evaluate_test.py",
              ["--config", f"configs/s{s}.yaml", "--out", f"s{s}_test", "--rules", "--upper", "--ckpts"]
              + [f"runs/s{s}/{g}_seed*" for g in LEARNED], f"results/s{s}_test.npz", main)
    _add_task(f"E{s + 3:02d}", "evaluate_test.py",
              ["--config", f"configs/s{s}.yaml", "--out", f"s{s}_position_only", "--set", "alignment.csi=position",
               "--rules", "--only-rules", *RULES4, "--ckpts"] + [f"runs/s{s}/{g}_seed*" for g in LEARNED if g != "ddqn5k"],
              f"results/s{s}_position_only.npz", main)
    _add_task(f"E{s + 6:02d}", "evaluate_test.py",
              ["--config", f"configs/s{s}.yaml", "--out", f"s{s}_extra", "--rules", "--only-rules", *RULES4,
               "--ckpts", f"runs/s{s}/rainbow_seed*", f"runs/s{s}/ppo_scratch_seed*", f"runs/s{s}/ppo_seed*"]
              + ([f"runs/s{s}/ddqn15k_nowarm_seed*"] if s > 1 else []), f"results/s{s}_extra.npz",
              rb + _of(PS, s))
    _add_task(f"E{s + 9:02d}", "evaluate_test.py",
              ["--config", f"configs/s{s}.yaml", "--out", f"s{s}_position_retrained", "--set", "alignment.csi=position",
               "--ckpts", f"runs/s{s}/ppo_pos_seed*"], f"results/s{s}_position_retrained.npz", _of(QP, s, 3))
    EVAL += [f"E{s:02d}", f"E{s + 3:02d}", f"E{s + 6:02d}", f"E{s + 9:02d}"]
_add_task("E13", "evaluate_test.py",
          ["--config", "configs/s2.yaml", "--out", "s2_diagnostics", "--rules", "--only-rules", "coverage_greedy",
           "sticky_cov_greedy", "matching", "--ckpts", "runs/s2/diag_*_seed*", "runs/s2/tune_*_seed*",
           "runs/s2/ddqn5k_seed*"], "results/s2_diagnostics.npz", DG + TU)
_add_task("E14", "evaluate_test.py",
          ["--config", "configs/s2.yaml", "--out", "s2_warmstart", "--rules", "--only-rules", "sticky_cov_greedy",
           "--ckpts", "runs/s2/diag_*_seed*", "runs/s2/ddqn5k_seed*"], "results/s2_warmstart.npz", DG)
_add_task("E15", "evaluate_test.py",
          ["--config", "configs/s2.yaml", "--out", "s2_costsweep", "--rules", "--only-rules", *SW,
           "--ckpts", "runs/s2_wx/*_seed*"], "results/s2_costsweep.npz", K2)
EVAL += ["E13", "E14", "E15"]
n = 16
for x, ov in XS.items():
    _add_task(f"E{n:02d}", "evaluate_test.py",
              ["--config", "configs/s3.yaml", "--out", f"{x}_test", "--set", ov, "--rules", "--only-rules", *RULES4,
               "--ckpts", f"runs/{x}/*_seed*"], f"results/{x}_test.npz", XR)
    EVAL.append(f"E{n:02d}")
    n += 1
for tag, ov in SENS.items():
    _add_task(f"E{n:02d}", "evaluate_test.py",
              ["--config", "configs/s2.yaml", "--out", f"sens_{tag}", "--set", ov, "--rules", "--only-rules",
               "coverage_greedy", "sticky_cov_greedy", "greedy_oracle", "matching", "--ckpts", f"runs/sens/ppo_{tag}_seed*"],
              f"results/sens_{tag}.npz", US)
    EVAL.append(f"E{n:02d}")
    n += 1
for tag, ov in SPEED.items():
    _add_task(f"E{n:02d}", "evaluate_test.py",
              ["--config", "configs/s2.yaml", "--out", f"speed_test_{tag}", "--set", *ov.split(), "--rules",
               "--only-rules", "coverage_greedy", "sticky_cov_greedy", "greedy_oracle",
               "--ckpts", "runs/speed/*_seed*", "runs/s2/ppo_seed*"], f"results/speed_test_{tag}.npz", GS)
    EVAL.append(f"E{n:02d}")
    n += 1
# switching-penalty family: kappa chosen on the 64 validation drops (seed 777), reported on the test drops
VAL = ["--set", "evaluation.test_seed=777", "evaluation.test_drops=64"]
for s in (2, 3):
    _add_task(f"E{n:02d}", "evaluate_test.py",
              ["--config", f"configs/s{s}.yaml", "--out", f"s{s}_val_kappa", *VAL, "--rules", "--only-rules",
               "greedy_oracle", *SW, "sticky_cov_greedy", "coverage_greedy", "matching", "round_robin"],
              f"results/s{s}_val_kappa.npz")
    EVAL.append(f"E{n:02d}")
    n += 1
_add_task(f"E{n:02d}", "evaluate_test.py", ["--config", "configs/s3.yaml", "--out", "s3_switch", "--rules",
                                           "--only-rules", *SW], "results/s3_switch.npz")
EVAL.append(f"E{n:02d}")
n += 1
# score-selected (best.pt) and return-selected (best_return.pt) checkpoints of the same runs
for s in (2, 3):
    for ck, tag in (("best_return.pt", "retsel"), ("best.pt", "scoresel")):
        _add_task(f"E{n:02d}", "evaluate_test.py",
                  ["--config", f"configs/s{s}.yaml", "--out", f"s{s}_{tag}", "--ckpt-name", ck]
                  + (["--rules", "--only-rules", *RULES4] if tag == "retsel" else [])
                  + ["--ckpts"] + [f"runs/s{s}/{g}_seed*" for g in ("ppo_rs", "ppo_scratch_rs", "hybrid_rs", "il_rs")],
                  f"results/s{s}_{tag}.npz", RS_OF[s])
        EVAL.append(f"E{n:02d}")
        n += 1
_add_task(f"E{n:02d}", "evaluate_test.py", ["--config", "configs/s3.yaml", "--out", "s3_wsweep", "--ckpt-name",
                                           "best_return.pt", "--ckpts", "runs/s3_wx/*_seed*"], "results/s3_wsweep.npz", W3)
EVAL.append(f"E{n:02d}")
n += 1
for tag, wx in WX.items():                      # matching uses omega_X as its keep bonus; the other rules do not
    _add_task(f"E{n:02d}", "evaluate_test.py", ["--config", "configs/s3.yaml", "--out", f"s3_matching_wx{tag}",
                                               "--set", f"reconfiguration.w_reconf={wx}", "--rules", "--only-rules",
                                               "matching"], f"results/s3_matching_wx{tag}.npz")
    EVAL.append(f"E{n:02d}")
    n += 1

# ================================================================ computational cost, tables, returns
_add_task("L01", "latency.py", ["--config", "configs/s3.yaml", "--ckpt", "runs/s3/ddqn15k_nowarm_seed1/checkpoints/best.pt",
                                "--hybrid-ckpt", "runs/s3/hybrid_seed1/checkpoints/best.pt"],
          "results/latency.json", [_of(HY, 3, 5)[0], DN[5]], exclusive=True)
_add_task("T01", "summarize.py", [], "results/summary.json", EVAL + ["L01"], exclusive=True)
JOBS["T01"]["soft"] = True                       # tabulate whatever exists even if one evaluation failed
_add_task("T02", "analysis_returns.py", [], "results/return_analysis.json", EVAL, exclusive=True)
JOBS["T02"]["soft"] = True


def select(spec: str) -> List[str]:
    """'PW01-PW10,E01' -> list of IDs in that order."""
    out: List[str] = []
    for part in [p.strip() for p in spec.split(",") if p.strip()]:
        m = re.fullmatch(r"([A-Z]+)(\d+)-([A-Z]+)?(\d+)", part)
        if m:
            pre, a, b = m.group(1), int(m.group(2)), int(m.group(4))
            width = len(m.group(2))
            ids = [f"{pre}{i:0{width}d}" for i in range(a, b + 1)]
        else:
            ids = [part]
        for i in ids:
            if i not in JOBS:
                raise SystemExit(f"[ERROR] unknown job id {i}")
            out.append(i)
    return out
