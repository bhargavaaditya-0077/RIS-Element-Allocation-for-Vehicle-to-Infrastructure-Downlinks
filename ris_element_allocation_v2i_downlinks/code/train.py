"""DDQN training (and the Rainbow-style DQN with --set agent.arch=noisy agent.per=true).

One round is one 10 ms frame on num_envs parallel drops; validation every eval_every_rounds rounds on 64 validation
drops; two checkpoints: best.pt (selection score) and best_return.pt (validation return).

    python train.py --config configs/s3.yaml --episodes 15008 --seed 1 --run-dir runs/s3/ddqn15k_seed1
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import os
import random
import sys
import time
import warnings
from datetime import datetime
from pathlib import Path
from typing import Any, Dict

import numpy as np
import torch
import yaml
from tqdm import tqdm

from environment.ris_v2i_env import (
    BASELINES, N_GLOBAL_FEATS, N_USER_FEATS, EnvConfig, RISEnv, rollout, rollout_window,
)
from agent.networks import AttnDQNAgent, AttnDQNConfig, NStepGPUReplay, PrioritizedNStepReplay

warnings.filterwarnings("ignore", message=".*flash attention.*")

TRAIN_BASELINES = ("round_robin", "greedy_oracle", "coverage_greedy", "sticky_cov_greedy", "rotate_cov_greedy")


def load_config(path: str) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def setup_torch(seed: int) -> None:
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)
        torch.backends.cuda.matmul.allow_tf32 = True
        torch.backends.cudnn.allow_tf32 = True


def make_agent_config(cfg: Dict[str, Any], env_cfg: EnvConfig, device: str,
                      total_updates: int) -> AttnDQNConfig:
    a = cfg["agent"]
    return AttnDQNConfig(
        n_users=env_cfg.N, n_user_feats=N_USER_FEATS, n_global_feats=N_GLOBAL_FEATS,
        include_cancellation=env_cfg.include_cancellation,
        edge_features=env_cfg.edge_features,
        d_model=int(a["d_model"]), n_heads=int(a["n_heads"]), n_layers=int(a["n_layers"]),
        ff_mult=int(a["ff_mult"]), learning_rate=float(a["learning_rate"]),
        lr_min=float(a["lr_min"]), total_updates=int(total_updates),
        gamma=float(a["gamma"]), n_step=int(a["n_step"]), tau=float(a["tau"]),
        grad_clip_norm=float(a["grad_clip_norm"]), device=device,
        arch=str(a.get("arch", "transformer")), mlp_hidden=int(a.get("mlp_hidden", 512)),
    )


def agent_policy(agent: AttnDQNAgent):
    def pol(env: RISEnv, obs: torch.Tensor) -> torch.Tensor:
        return agent.act(obs, env.action_mask(), 0.0)
    return pol


def make_eval_env(cfg: Dict[str, Any], env_cfg: EnvConfig, device: str) -> RISEnv:
    """Fresh env on the VALIDATION drops (checkpoint selection only)."""
    ev = cfg["evaluation"]
    return RISEnv(env_cfg, int(ev.get("val_drops", ev["num_drops"])), device,
                      int(ev.get("val_seed", ev["seed"])))


def eval_window(cfg, env_cfg, device, policy, net: torch.nn.Module | None = None) -> Dict[str, Any]:
    """net: put this network in eval mode while evaluating (noisy layers use their mean weights)."""
    env = make_eval_env(cfg, env_cfg, device)
    was = net.training if net is not None else None
    if net is not None:
        net.eval()
    per, ret = [], []
    with torch.no_grad():
        for _ in range(env.W):
            env.new_frame()
            per.append(rollout(env, policy))
            ret.append((env.U - float(env_cfg.w_reconf) * env.n_changed).mean().item())
            env.end_frame()
    out = {**{k: sum(r[k] for r in per) / len(per) for k in per[0]}, **env.time_metrics(),
           "return_G": float(np.mean(ret))}
    if net is not None and was:
        net.train()
    del env
    return out


def is_feasible(ev: Dict[str, float], tgt: Dict[str, float]) -> bool:
    return (ev["sum_rate"] >= tgt["sum_rate"] and ev["jfi"] >= tgt["jfi"]
            and ev["served_users"] >= tgt.get("served", 0.0)
            and ev.get("reliable_users", 0.0) >= tgt.get("reliable", 0.0)
            and ev.get("reconf_chunks", 0.0) <= tgt.get("reconf_chunks", 1e9))


def select_score(ev: Dict[str, float], tgt: Dict[str, float]) -> float:
    """best.pt: feasibility first, then 1 reliable user ~ 10 bps/Hz of sum-rate
    ~ 100 owner changes per frame."""
    return ((1e3 if is_feasible(ev, tgt) else 0.0) + 10.0 * ev["reliable_users"] + ev["sum_rate"]
            - 0.1 * ev.get("reconf_chunks", 0.0))


def load_widened(net: torch.nn.Module, sd: Dict[str, torch.Tensor]) -> int:
    """Load an older state_dict (fewer user features).  Widened input layers
    keep the old weights and get ZERO columns for the new features, so the
    warm-started policy starts exactly as the old policy."""
    own = net.state_dict()
    widened = 0
    for k, v in sd.items():
        if k in own and own[k].shape != v.shape:
            if own[k].dim() == 2 and own[k].shape[0] == v.shape[0] and own[k].shape[1] > v.shape[1]:
                w = torch.zeros_like(own[k])
                w[:, : v.shape[1]] = v
                sd = {**sd, k: w}
                widened += 1
            else:
                raise ValueError(f"cannot adapt {k}: {tuple(v.shape)} -> {tuple(own[k].shape)}")
    net.load_state_dict(sd)
    return widened


FIELDS = ["round", "episodes", "epsilon", "lr", "demo_frac", "train_sum_rate", "train_jfi",
          "train_served", "train_covered", "train_reliable", "loss", "updates", "buffer",
          "eval_sum_rate", "eval_jfi", "eval_served", "eval_covered", "eval_p5_rate",
          "eval_reliable", "eval_never", "eval_min_time_cov", "eval_time_jfi", "eval_reconf",
          "eval_flips", "train_reconf", "round_s", "wall_s", "eval_return"]


def fmt_ev(ev: Dict[str, Any]) -> str:
    return (f"R={ev['sum_rate']:.2f}  JFI={ev['jfi']:.3f}  covered/frame={ev['covered_users']:.1f}  "
            f"reliable={ev['reliable_users']:.1f}  never={ev['never_covered']:.1f}  "
            f"time-JFI={ev['time_jfi']:.3f}  owner changes={ev['reconf_chunks']:.1f}/{128}  "
            f"tput={ev['sum_rate'] * 20.0 / 30.0:.1f} Mbit/s")


RESUME_FILE = "resume.pt"


def _rng_state() -> Dict[str, Any]:
    return {"py": random.getstate(), "np": np.random.get_state(), "torch": torch.get_rng_state(),
            "cuda": torch.cuda.get_rng_state_all() if torch.cuda.is_available() else []}


def _set_rng_state(s: Dict[str, Any]) -> None:
    random.setstate(s["py"]); np.random.set_state(s["np"]); torch.set_rng_state(s["torch"])
    if torch.cuda.is_available() and s["cuda"]:
        torch.cuda.set_rng_state_all(s["cuda"])


def save_resume(path: Path, state: Dict[str, Any]) -> None:
    """Atomic write (temp file, then rename), so an interruption never leaves a broken file."""
    tmp = path.with_suffix(".tmp")
    torch.save(state, tmp)
    os.replace(tmp, path)


def train(cfg: Dict[str, Any], num_episodes: int, run_dir: Path, device: str,
          quiet: bool = False, resume: bool = False, resume_every: int = 0) -> Dict[str, Any]:
    """resume_every > 0: every that many rounds write run_dir/resume.pt (model, target, optimiser,
    scheduler, replay buffer, counters, best-so-far, history, RNG states).  resume=True: continue
    from it if it exists.  A resumed run starts a fresh set of training drops (env seed + 7919 x
    round), so it is statistically, not bit-for-bit, the same as an uninterrupted run.
    Defaults (0 / False) = plain DDQN."""
    seed = int(cfg["seed"])
    setup_torch(seed)
    env_cfg = EnvConfig.from_yaml(cfg)
    a_cfg, t_cfg = cfg["agent"], cfg["training"]
    B = int(t_cfg["num_envs"])

    env = RISEnv(env_cfg, B, device, seed)
    n_rounds = max(1, math.ceil(num_episodes / B))
    total_eps = n_rounds * B
    upd = int(a_cfg["updates_per_step"])
    train_start = int(a_cfg["train_start"])
    warm_rounds = math.ceil(train_start / (B * env.J))
    total_updates = max(1, (n_rounds - warm_rounds) * env.J * upd)

    agent = AttnDQNAgent(make_agent_config(cfg, env_cfg, device, total_updates), seed)
    init = t_cfg.get("init_ckpt")
    nw = 0
    if init and str(a_cfg.get("arch", "transformer")) in ("mlp", "noisy"):
        raise SystemExit(f"[ERROR] arch={a_cfg['arch']} cannot load the Transformer warm start: add --init-ckpt none")
    if init:
        ck = torch.load(init, map_location="cpu")
        nw = load_widened(agent.online, ck["online"])
        load_widened(agent.target, ck["target"])
        mode = str(t_cfg.get("init_mode", "full"))
        if mode != "full":
            fresh = AttnDQNAgent(make_agent_config(cfg, env_cfg, device, total_updates), seed + 1000).online
            with torch.no_grad():
                if mode == "reset_heads":
                    for name in ("adv_user", "adv_cancel", "value"):
                        h = getattr(agent.online, name, None)
                        if h is not None:
                            h.load_state_dict(getattr(fresh, name).state_dict())
                elif mode == "shrink_perturb":
                    lam, sig = float(t_cfg.get("init_shrink", 0.4)), float(t_cfg.get("init_noise", 0.1))
                    for p, q in zip(agent.online.parameters(), fresh.parameters()):
                        p.mul_(lam).add_(sig * q)
                else:
                    raise SystemExit(f"[ERROR] training.init_mode must be full | reset_heads | shrink_perturb, not {mode}")
            agent.target.load_state_dict(agent.online.state_dict())
            init = f"{init} [{mode}]"
            del fresh
    per = bool(a_cfg.get("per", False))
    if per:
        buf = PrioritizedNStepReplay(int(a_cfg["buffer_size"]), env.state_dim, env.action_dim, agent.device,
                                     alpha=float(a_cfg.get("per_alpha", 0.6)))
    else:
        buf = NStepGPUReplay(int(a_cfg["buffer_size"]), env.state_dim, env.action_dim, agent.device)
    beta0 = float(a_cfg.get("per_beta0", 0.4))
    gamma, n_step = float(a_cfg["gamma"]), int(a_cfg["n_step"])

    eps0, eps1 = float(a_cfg["epsilon_start"]), float(a_cfg["epsilon_end"])
    decay_eps = max(1.0, float(a_cfg["epsilon_decay_frac"]) * total_eps)
    bs = int(a_cfg["batch_size"])
    eval_every = int(t_cfg["eval_every_rounds"])
    save_every = int(t_cfg["save_every_rounds"])
    tgt = cfg.get("targets", {"sum_rate": 15.0, "jfi": 0.5, "served": 29.0})
    demo0 = float(t_cfg.get("demo_frac_start", 0.0))
    demo_decay = max(1.0, float(t_cfg.get("demo_decay_frac", 0.5)) * total_eps)
    demo_pol = BASELINES[t_cfg.get("demo_policy", "queue_cov_greedy")]

    run_dir.mkdir(parents=True, exist_ok=True)
    ckpt_dir = run_dir / "checkpoints"
    ckpt_dir.mkdir(exist_ok=True)
    log_path = run_dir / "train_log.csv"
    res_path = run_dir / RESUME_FILE
    R = None
    if resume and res_path.exists():
        R = torch.load(res_path, map_location="cpu", weights_only=False)
        if int(R["n_rounds"]) != n_rounds:
            raise SystemExit(f"[ERROR] {res_path} is for {R['n_rounds']} rounds, this run has {n_rounds}")
    if R is None:
        with open(log_path, "w", newline="", encoding="utf-8") as f:
            csv.DictWriter(f, fieldnames=FIELDS).writeheader()
    with open(run_dir / "config_used.yaml", "w", encoding="utf-8") as f:
        yaml.safe_dump(cfg, f, sort_keys=False)

    n_params = sum(p.numel() for p in agent.online.parameters())
    if not quiet:
        print(f"[INFO] {cfg.get('scenario', {}).get('name', '')}  seed={seed}  channel={env_cfg.channel_model} + {env_cfg.access}  tower {env_cfg.tx_power_dbm:.0f} dBm  alignment={env_cfg.alignment} (Kalman)  device={agent.device}  envs={B}  rounds={n_rounds} (= frames)  "
              f"window W={env.W} frames ({env.W * env_cfg.frame_ms:.0f} ms)  rho={env_cfg.rho}  "
              f"w_queue={env_cfg.w_queue}")
        print(f"[INFO] state_dim={env.state_dim}  actions={env.action_dim}  params={n_params/1e3:.0f}k  "
              f"updates~{total_updates}  warm start: {init or 'none'} ({nw} layer(s) widened)")
        if per or agent.cfg.arch == "noisy":
            print(f"[INFO] Rainbow-style parts: arch={agent.cfg.arch} (noisy heads)  prioritised replay={per} "
                  f"(alpha {getattr(buf, 'alpha', '-')}, beta {beta0} -> 1)  dueling + double + n-step={n_step}")
        print(f"[INFO] run dir: {run_dir}")
    best_score, best_eval, history = -1e9, None, []
    best_ret = -1e9
    episodes_done, t0, start_rnd = 0, time.time(), 1
    if R is not None:
        agent.online.load_state_dict(R["online"]); agent.target.load_state_dict(R["target"])
        agent.opt.load_state_dict(R["opt"]); agent.sched.load_state_dict(R["sched"])
        agent.updates = int(R["updates"])
        b = R["buffer"]
        n = int(b["size"])
        for k in ("s", "s2", "a", "R", "gn", "m2"):
            getattr(buf, k)[:n] = b[k].to(agent.device)
        buf.ptr, buf.size = int(b["ptr"]), n
        if per and "p" in b:
            buf.p[:n] = b["p"].to(agent.device)
            buf.max_p = float(b["max_p"])
        start_rnd, episodes_done = int(R["round"]) + 1, int(R["episodes"])
        best_score, best_eval, history = R["best_score"], R["best_eval"], R["history"]
        best_ret = float(R.get("best_ret", -1e9))
        baselines = R["baselines"]
        t0 = time.time() - float(R["wall_s"])
        _set_rng_state(R["rng"])
        del env
        env = RISEnv(env_cfg, B, device, seed + 7919 * start_rnd)
        del R
        if not quiet:
            print(f"[RESUME] continuing from round {start_rnd - 1} of {n_rounds} ({episodes_done} episodes, "
                  f"buffer {buf.size}, best so far round {best_eval['round'] if best_eval else '-'}); "
                  f"baselines taken from the first part of the run")
    else:
        if not quiet:
            print(f"[INFO] validation window baselines ({cfg['evaluation'].get('val_drops', 64)} drops x {env.W} frames):")
        baselines = {}
        for name in TRAIN_BASELINES:
            baselines[name] = eval_window(cfg, env_cfg, device, BASELINES[name])
            if not quiet:
                print(f"         {name:<17s} {fmt_ev(baselines[name])}")

    pbar = tqdm(range(start_rnd, n_rounds + 1), desc=f"DDQN {cfg.get('scenario', {}).get('name', '')} s{seed}", unit="rnd", dynamic_ncols=True,
                mininterval=1.0, disable=quiet, initial=start_rnd - 1, total=n_rounds)
    for rnd in pbar:
        t_r = time.time()
        eps = eps0 + (eps1 - eps0) * min(1.0, episodes_done / decay_eps)
        demo_frac = demo0 * max(0.0, 1.0 - episodes_done / demo_decay)
        n_demo = int(round(demo_frac * B))
        is_demo = torch.arange(B, device=agent.device) < n_demo
        env.new_frame()
        obs = env.reset_episode()
        mask = env.action_mask()
        obs_l, mask_l, act_l, rew_l = [obs], [mask], [], []
        loss_sum = torch.zeros((), device=agent.device)
        n_upd = 0
        done = False
        while not done:
            act = agent.act(obs, mask, eps)
            if n_demo > 0:
                act = torch.where(is_demo, demo_pol(env, obs).to(act.dtype), act)
            obs, rew, done, _ = env.step(act)
            mask = env.action_mask()
            obs_l.append(obs); mask_l.append(mask); act_l.append(act); rew_l.append(rew)
            if buf.size >= train_start:
                for _ in range(upd):
                    if per:
                        beta = beta0 + (1.0 - beta0) * min(1.0, agent.updates / max(1, total_updates))
                        batch, idx, w = buf.sample_per(bs, beta)
                        loss_sum += agent.update(batch, w)
                        buf.update_priorities(idx, agent.last_td)
                    else:
                        loss_sum += agent.update(buf.sample(bs))
                n_upd += upd
        buf.add_episode(torch.stack(obs_l), torch.stack(act_l), torch.stack(rew_l),
                        torch.stack(mask_l), gamma, n_step)
        env.end_frame()
        episodes_done += B

        tm = env.time_metrics()
        row: Dict[str, Any] = {k: "" for k in FIELDS}
        row.update({
            "round": rnd, "episodes": episodes_done, "epsilon": round(eps, 4),
            "lr": f"{agent.lr():.2e}", "demo_frac": round(demo_frac, 3),
            "train_sum_rate": round(env.sum_rate.mean().item(), 4),
            "train_jfi": round(env.jfi.mean().item(), 4),
            "train_served": round((env.L > 0).sum(1).float().mean().item(), 2),
            "train_covered": round((env.rate >= env_cfg.r_min).sum(1).float().mean().item(), 2),
            "train_reliable": round(tm["reliable_users"], 2),
            "train_reconf": round(env.n_changed.mean().item(), 2),
            "loss": round(loss_sum.item() / max(1, n_upd), 6),
            "updates": agent.updates, "buffer": buf.size,
        })
        if rnd % eval_every == 0 or rnd == n_rounds:
            ev = eval_window(cfg, env_cfg, device, agent_policy(agent), agent.online)
            row.update(eval_sum_rate=round(ev["sum_rate"], 4), eval_jfi=round(ev["jfi"], 4),
                       eval_served=round(ev["served_users"], 2),
                       eval_covered=round(ev["covered_users"], 2),
                       eval_p5_rate=round(ev["p5_user_rate"], 4),
                       eval_reliable=round(ev["reliable_users"], 2),
                       eval_never=round(ev["never_covered"], 2),
                       eval_min_time_cov=round(ev["min_time_cov"], 3),
                       eval_time_jfi=round(ev["time_jfi"], 4),
                       eval_reconf=round(ev["reconf_chunks"], 2),
                       eval_flips=round(ev["elem_flips"], 1), eval_return=round(ev["return_G"], 3))
            history.append({"round": rnd, "eps": eps, **ev})
            score = select_score(ev, tgt)
            if score > best_score:
                best_score, best_eval = score, {**ev, "round": rnd, "episodes": episodes_done}
                agent.save(ckpt_dir / "best.pt", {"env_cfg": env_cfg.to_dict(),
                                                  "round": rnd, "eval": best_eval})
            if ev["return_G"] > best_ret:
                best_ret = ev["return_G"]
                agent.save(ckpt_dir / "best_return.pt", {"env_cfg": env_cfg.to_dict(), "round": rnd,
                                                         "eval": {**ev, "round": rnd}})
            pbar.set_postfix_str(f"R={ev['sum_rate']:.1f} J={ev['jfi']:.2f} "
                                 f"rel={ev['reliable_users']:.1f} chg={ev['reconf_chunks']:.0f} best@{best_eval['round']}")
        if rnd % save_every == 0:
            agent.save(ckpt_dir / f"ckpt_round{rnd:04d}.pt", {"env_cfg": env_cfg.to_dict(),
                                                             "round": rnd})
        row["round_s"] = round(time.time() - t_r, 3)
        row["wall_s"] = round(time.time() - t0, 1)
        with open(log_path, "a", newline="", encoding="utf-8") as f:
            csv.DictWriter(f, fieldnames=FIELDS).writerow(row)
        if resume_every > 0 and rnd % resume_every == 0 and rnd < n_rounds:
            n = buf.size
            save_resume(res_path, {
                "n_rounds": n_rounds, "round": rnd, "episodes": episodes_done,
                "online": agent.online.state_dict(), "target": agent.target.state_dict(),
                "opt": agent.opt.state_dict(), "sched": agent.sched.state_dict(), "updates": agent.updates,
                "buffer": {"s": buf.s[:n].cpu(), "s2": buf.s2[:n].cpu(), "a": buf.a[:n].cpu(),
                           "R": buf.R[:n].cpu(), "gn": buf.gn[:n].cpu(), "m2": buf.m2[:n].cpu(),
                           "ptr": buf.ptr, "size": n,
                           **({"p": buf.p[:n].cpu(), "max_p": buf.max_p} if per else {})},
                "best_score": best_score, "best_eval": best_eval, "history": history, "best_ret": best_ret,
                "baselines": baselines, "wall_s": time.time() - t0, "rng": _rng_state()})
    pbar.close()
    if res_path.exists():
        res_path.unlink()

    agent.save(ckpt_dir / "final.pt", {"env_cfg": env_cfg.to_dict(), "round": n_rounds})
    final_eval = history[-1] if history else eval_window(cfg, env_cfg, device, agent_policy(agent), agent.online)
    best = best_eval or final_eval
    strip = lambda d: {k: v for k, v in d.items() if k != "time_cov_sorted"}
    summary = {
        "experiment": cfg.get("experiment", "ris_v2i"),
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "M": env_cfg.M, "N": env_cfg.N, "episodes": episodes_done, "rounds": n_rounds,
        "updates": agent.updates, "params": n_params,
        "wall_time_min": round((time.time() - t0) / 60.0, 2),
        "device": str(agent.device),
        "gpu": torch.cuda.get_device_name(0) if torch.cuda.is_available() else "cpu",
        "peak_gpu_mem_mb": (round(torch.cuda.max_memory_allocated() / 2**20, 1)
                            if torch.cuda.is_available() else 0.0),
        "final_eval": strip(final_eval), "best_eval": strip(best),
        "baselines": {k: strip(v) for k, v in baselines.items()},
        "eval_history": [strip(h) for h in history],
        "targets": tgt, "targets_met_best": is_feasible(best, tgt),
    }
    with open(run_dir / "summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    return summary


def main() -> int:
    p = argparse.ArgumentParser(description="DDQN and Rainbow-style DQN training for RIS tile allocation")
    p.add_argument("--config", default="configs/s3.yaml")
    p.add_argument("--episodes", type=int, default=None)
    p.add_argument("--seed", type=int, default=None)
    p.add_argument("--no-cuda", action="store_true")
    p.add_argument("--run-dir", default=None)
    p.add_argument("--init-ckpt", default=None, help="warm-start checkpoint ('none' = scratch)")
    p.add_argument("--set", nargs="*", default=[], help="config overrides key.sub=value")
    p.add_argument("--quick-baselines", action="store_true", help="skip the evaluation of the reference rules")
    p.add_argument("--resume", action="store_true", help="continue from run-dir/resume.pt if it exists")
    p.add_argument("--resume-every", type=int, default=0, help="write resume.pt every N rounds (0 = off)")
    args = p.parse_args()

    from bench import load_config as _load
    cfg = _load(args.config, args.set)
    if args.quick_baselines:
        global TRAIN_BASELINES
        TRAIN_BASELINES = ()
    if args.init_ckpt is not None:
        cfg["training"]["init_ckpt"] = None if args.init_ckpt.lower() == "none" else args.init_ckpt
    if args.seed is not None:
        cfg["seed"] = args.seed
    n_ep = args.episodes if args.episodes is not None else int(cfg["training"]["num_episodes"])
    device = "cpu" if args.no_cuda else cfg["training"]["device"]
    if device == "cuda" and not torch.cuda.is_available():
        print(f"[ERROR] config asks for cuda but this python has no CUDA torch: {sys.executable} "
              f"(torch {torch.__version__}). Use the conda environment of environment.yml, or pass --no-cuda.")
        return 1
    print(f"[INFO] python {sys.executable}  torch {torch.__version__}  device={device}"
          + (f" ({torch.cuda.get_device_name(0)})" if device == "cuda" else ""))
    run_dir = Path(args.run_dir or f"runs/run_{datetime.now():%Y%m%d_%H%M%S}").resolve()

    s = train(cfg, n_ep, run_dir, device, resume=args.resume, resume_every=args.resume_every)
    b = s["best_eval"]
    print("\n" + "=" * 100)
    print(f"DDQN TRAINING COMPLETE  ({cfg.get('scenario', {}).get('name', '')}, seed {cfg['seed']})")
    print("=" * 100)
    print(f"  episodes={s['episodes']}  updates={s['updates']}  params={s['params']/1e3:.0f}k  "
          f"wall={s['wall_time_min']} min  peak GPU mem={s['peak_gpu_mem_mb']} MB")
    print("  validation history (window of W frames; full per-round log in train_log.csv):")
    print(f"  {'round':>5s} {'eps':>5s} {'sum-rate':>9s} {'JFI':>6s} {'cov/frame':>10s} {'reliable':>9s} "
          f"{'never':>6s} {'min tcov':>9s} {'time-JFI':>9s} {'chg/frame':>10s} {'flips':>7s}")
    for h in s["eval_history"]:
        print(f"  {h['round']:>5d} {h['eps']:>5.2f} {h['sum_rate']:>9.2f} {h['jfi']:>6.3f} "
              f"{h['covered_users']:>10.1f} {h['reliable_users']:>9.1f} {h['never_covered']:>6.1f} "
              f"{h['min_time_cov']:>9.2f} {h['time_jfi']:>9.3f} {h['reconf_chunks']:>10.1f} {h['elem_flips']:>7.0f}")
    print(f"  BEST  (round {b.get('round')}): {fmt_ev(b)}")
    print(f"  targets {s['targets']} met: {s['targets_met_best']}")
    print(f"  outputs: {run_dir}")
    return 0


if __name__ == "__main__":
    from runlog import run as _runlog_run
    sys.exit(_runlog_run(main))
