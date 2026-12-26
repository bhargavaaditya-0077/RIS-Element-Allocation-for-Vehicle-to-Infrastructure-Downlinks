"""Runs jobs of jobs.py on one machine, N at a time; restartable (finished jobs are skipped).

    python run_queue.py --jobs PW01-PW10 --parallel 2
    python run_queue.py --jobs DQ01-DQ30 --parallel auto     # picks the number of parallel runs
"""
from __future__ import annotations

import argparse
import csv
import os
import shutil
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

from jobs import JOBS, select

HERE = Path(__file__).resolve().parent
PY = sys.executable


def log(msg: str) -> None:
    line = f"[QUEUE {datetime.now():%Y-%m-%d %H:%M:%S}] {msg}"
    print(line, flush=True)
    with open(HERE / "logs" / "queue.log", "a", encoding="utf-8") as f:
        f.write(line + "\n")


def child_env(threads: int, gpu: int | None = None) -> dict:
    env = dict(os.environ)
    env.pop("RIS_RUNLOG_ACTIVE", None)
    env.update(OMP_NUM_THREADS=str(threads), MKL_NUM_THREADS=str(threads), PYTHONUNBUFFERED="1")
    if gpu is not None:
        env["CUDA_VISIBLE_DEVICES"] = str(gpu)
    return env


def count_gpus() -> int:
    try:
        out = subprocess.run(["nvidia-smi", "-L"], capture_output=True, text=True, timeout=30).stdout
        return max(1, sum(1 for l in out.splitlines() if l.startswith("GPU ")))
    except Exception:
        return 1


def mean_round_s(run_dir: Path, lo: int = 3, hi: int = 10) -> float | None:
    try:
        rows = list(csv.DictReader(open(run_dir / "train_log.csv", encoding="utf-8")))
    except FileNotFoundError:
        return None
    v = [float(r["round_s"]) for r in rows if lo <= int(r["round"]) <= hi and r.get("round_s")]
    return sum(v) / len(v) if v else None


def benchmark(threads_total: int, max_k: int = 4) -> int:
    """k runs of job DQ01 at once for 10 rounds; returns the k with the highest rounds/second."""
    log(f"benchmark: 1..{max_k} parallel runs, 10 rounds each")
    base = JOBS["DQ01"]["cmd"]
    res = {}
    for k in range(1, max_k + 1):
        procs, dirs = [], []
        for j in range(k):
            rd = HERE / "runs" / "bench" / f"k{k}_{j}"
            shutil.rmtree(rd, ignore_errors=True)
            cmd = [PY] + [c for c in base] + ["--episodes", "320", "--quick-baselines", "--run-dir", str(rd),
                                              "--id", f"BENCH_k{k}_{j}"]
            procs.append(subprocess.Popen(cmd, cwd=HERE, env=child_env(max(1, threads_total // k)),
                                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL))
            dirs.append(rd)
        for p in procs:
            p.wait()
        t = [mean_round_s(d) for d in dirs]
        if any(x is None for x in t):
            log(f"  k={k}: failed (out of memory?) -> stop benchmark")
            break
        tm = sum(t) / len(t)
        res[k] = (tm, k / tm)
        log(f"  k={k}: {tm:6.2f} s/round per run -> {k / tm:.3f} rounds/s in total")
    best = max(res, key=lambda k: res[k][1]) if res else 1
    with open(HERE / "bench_report.txt", "w", encoding="utf-8") as f:
        f.write(f"parallel-run benchmark {datetime.now():%Y-%m-%d %H:%M}  (job DQ01, rounds 3-10)\n")
        for k, (tm, thr) in res.items():
            f.write(f"k={k}: {tm:.2f} s/round per run, {thr:.3f} rounds/s total, "
                    f"one 15k run ~{tm * 469 / 3600:.1f} h\n")
        f.write(f"chosen parallel = {best}\n")
    log(f"benchmark: chosen parallel = {best}")
    return best


def done(rid: str) -> bool:
    return (HERE / JOBS[rid]["done"]).exists()


def ready(rid: str, selected: set, running: dict, failed: set) -> bool:
    """Dependencies of this queue finished (or failed, for 'soft' jobs); exclusive jobs run alone."""
    j = JOBS[rid]
    if any(d in selected and not done(d) and not (j.get("soft") and d in failed) for d in j.get("after", [])):
        return False
    if j.get("exclusive") and running:
        return False
    if any(JOBS[r].get("exclusive") for r in running):
        return False
    return True


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", default="DQ01-DQ10")
    ap.add_argument("--parallel", default="auto", help="number of jobs at once, or 'auto' (benchmark)")
    ap.add_argument("--resume-every", type=int, default=25, help="DDQN resume file every N rounds")
    ap.add_argument("--max-hours", type=float, default=10.0, help="no new job after this many hours")
    ap.add_argument("--threads", type=int, default=os.cpu_count() or 4, help="CPU threads shared by the jobs")
    ap.add_argument("--benchmark-only", action="store_true")
    ap.add_argument("--gpus", default="auto", help="GPUs to spread the jobs over ('auto' = all visible)")
    a = ap.parse_args()
    ngpu = count_gpus() if a.gpus == "auto" else max(1, int(a.gpus))
    (HERE / "logs").mkdir(exist_ok=True)
    t_end = time.time() + a.max_hours * 3600
    k = benchmark(a.threads) if (a.parallel == "auto" or a.benchmark_only) else int(a.parallel)
    if a.benchmark_only:
        return 0
    selected = set(select(a.jobs))
    todo = [r for r in select(a.jobs) if not done(r)]
    log(f"jobs: {a.jobs} -> {len(todo)} to run ({', '.join(todo)}), {k} at a time on {ngpu} GPU(s), "
        f"no new job after {datetime.fromtimestamp(t_end):%Y-%m-%d %H:%M}")
    running: dict = {}
    gpu_of: dict = {}
    failed: set = set()
    while todo or running:
        for rid, p in list(running.items()):
            if p.poll() is not None:
                ok = p.returncode == 0 and done(rid)
                log(f"{rid} finished: {'OK' if ok else f'ERROR (code {p.returncode})'}")
                if not ok:
                    failed.add(rid)
                del running[rid]
                gpu_of.pop(rid, None)
        for rid in [r for r in todo if any(d in failed for d in JOBS[r].get("after", []))]:
            if JOBS[rid].get("soft"):
                continue
            log(f"{rid} skipped: a job it depends on failed")
            todo.remove(rid)
            failed.add(rid)
        while len(running) < k and time.time() < t_end:
            rid = next((r for r in todo if ready(r, selected, running, failed)), None)
            if rid is None:
                if not running and todo:
                    log(f"nothing can start (dependencies missing): {', '.join(todo)}")
                    todo.clear()
                break
            todo.remove(rid)
            j = JOBS[rid]
            cmd = [PY] + j["cmd"] + ["--id", rid]
            if j["kind"] == "ddqn":
                cmd += ["--resume", "--resume-every", str(a.resume_every)]
            gpu = None
            if ngpu > 1:
                load = [list(gpu_of.values()).count(g) for g in range(ngpu)]
                gpu = load.index(min(load))
                gpu_of[rid] = gpu
            log(f"start {rid}{'' if gpu is None else f' on GPU {gpu}'}: {' '.join(cmd[1:])}")
            running[rid] = subprocess.Popen(cmd, cwd=HERE, env=child_env(max(1, a.threads // k), gpu),
                                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if todo and time.time() >= t_end and not running:
            log(f"max hours reached; not started: {', '.join(todo)}")
            break
        time.sleep(20)
    left = [r for r in select(a.jobs) if not done(r)]
    log(f"queue finished. not done: {', '.join(left) if left else 'none'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
