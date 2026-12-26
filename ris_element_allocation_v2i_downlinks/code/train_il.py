"""Imitation learning (DAgger) from a rule teacher.

    python train_il.py --config configs/s3.yaml --seed 1 --run-dir runs/s3/il_seed1
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import sys
import time
from pathlib import Path

import torch
import torch.nn.functional as F
import yaml
from tqdm import tqdm

from bench import load_config
from environment.ris_v2i_env import BASELINES, EnvConfig, RISEnv
from agent.networks import AttnDQNAgent
from train import agent_policy, eval_window, load_widened, make_agent_config, select_score, setup_torch


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--config", required=True)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--episodes", type=int, default=None)
    p.add_argument("--run-dir", required=True)
    p.add_argument("--set", nargs="*", default=[])
    a = p.parse_args()
    cfg = load_config(a.config, a.set)
    cfg["seed"] = a.seed
    setup_torch(a.seed)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    env_cfg = EnvConfig.from_yaml(cfg)
    t_cfg, il = cfg["training"], cfg["imitation"]
    B = int(t_cfg["num_envs"])
    n_ep = a.episodes or int(t_cfg["num_episodes"])
    n_rounds = max(1, math.ceil(n_ep / B))
    env = RISEnv(env_cfg, B, device, a.seed)
    agent = AttnDQNAgent(make_agent_config(cfg, env_cfg, device, 1), a.seed)
    if t_cfg.get("init_ckpt"):
        load_widened(agent.online, torch.load(t_cfg["init_ckpt"], map_location="cpu")["online"])
    opt = torch.optim.AdamW(agent.online.parameters(), lr=float(il["learning_rate"]), weight_decay=1e-5)
    teacher = BASELINES[il["teacher"]]
    cap = 200_000
    S = torch.empty(cap, env.state_dim, dtype=torch.float16, device=agent.device)
    Y = torch.empty(cap, dtype=torch.long, device=agent.device)
    Mk = torch.empty(cap, env.action_dim, dtype=torch.bool, device=agent.device)
    ptr = size = 0
    bs, upd = int(il["batch_size"]), int(il["updates_per_step"])
    dag = max(1.0, float(il["dagger_frac"]) * n_rounds)
    tgt = cfg["targets"]
    run = Path(a.run_dir).resolve()
    (run / "checkpoints").mkdir(parents=True, exist_ok=True)
    with open(run / "config_used.yaml", "w", encoding="utf-8") as f:
        yaml.safe_dump(cfg, f, sort_keys=False)
    log = open(run / "train_log.csv", "w", newline="", encoding="utf-8")
    wr = csv.writer(log)
    wr.writerow(["round", "beta", "loss", "acc", "eval_sum_rate", "eval_reliable", "eval_reconf", "wall_s"])
    best, best_ev, t0 = -1e9, None, time.time()
    best_ret = -1e9
    print(f"[INFO] IL {cfg['scenario']['name']} seed={a.seed} teacher={il['teacher']} "
          f"rounds={n_rounds} device={agent.device}")
    pbar = tqdm(range(1, n_rounds + 1), desc=f"IL {cfg['scenario']['name']} s{a.seed}", unit="rnd")
    for rnd in pbar:
        beta = max(0.0, 1.0 - (rnd - 1) / dag)
        env.new_frame()
        obs = env.reset_episode()
        done, lsum, asum, nup = False, 0.0, 0.0, 0
        while not done:
            mask = env.action_mask()
            y = teacher(env, obs)
            with torch.no_grad():
                s_act = agent.act(obs, mask, 0.0)
            use_t = torch.rand(B, device=agent.device) < beta
            idx = (torch.arange(B, device=agent.device) + ptr) % cap
            S[idx], Y[idx], Mk[idx] = obs.to(torch.float16), y.long(), mask
            ptr = (ptr + B) % cap
            size = min(size + B, cap)
            obs, _, done, _ = env.step(torch.where(use_t, y.to(s_act.dtype), s_act))
            if size >= int(il.get("warmup", 4096)):
                agent.online.train()
                for _ in range(upd):
                    j = torch.randint(0, size, (bs,), device=agent.device)
                    logits = agent.online(S[j].float()).masked_fill(~Mk[j], float("-inf"))
                    loss = F.cross_entropy(logits, Y[j])
                    opt.zero_grad(set_to_none=True)
                    loss.backward()
                    torch.nn.utils.clip_grad_norm_(agent.online.parameters(), 10.0)
                    opt.step()
                    lsum += loss.item()
                    asum += (logits.argmax(1) == Y[j]).float().mean().item()
                    nup += 1
        env.end_frame()
        row = [rnd, round(beta, 3), round(lsum / max(1, nup), 4), round(asum / max(1, nup), 4), "", "", "",
               round(time.time() - t0, 1)]
        if rnd % int(t_cfg["eval_every_rounds"]) == 0 or rnd == n_rounds:
            agent.online.eval()
            ev = eval_window(cfg, env_cfg, device, agent_policy(agent))
            row[4:7] = [round(ev["sum_rate"], 3), round(ev["reliable_users"], 2), round(ev["reconf_chunks"], 1)]
            sc = select_score(ev, tgt)
            if sc > best:
                best, best_ev = sc, {**ev, "round": rnd}
                agent.target.load_state_dict(agent.online.state_dict())
                agent.save(run / "checkpoints" / "best.pt", {"env_cfg": env_cfg.to_dict(), "round": rnd,
                                                              "method": "imitation", "teacher": il["teacher"]})
            if ev["return_G"] > best_ret:
                best_ret = ev["return_G"]
                agent.target.load_state_dict(agent.online.state_dict())
                agent.save(run / "checkpoints" / "best_return.pt", {"env_cfg": env_cfg.to_dict(), "round": rnd,
                                                                     "method": "imitation", "teacher": il["teacher"]})
            pbar.set_postfix_str(f"acc={row[3]:.2f} R={ev['sum_rate']:.1f} rel={ev['reliable_users']:.1f} best@{best_ev['round']}")
        wr.writerow(row); log.flush()
    log.close()
    strip = {k: v for k, v in best_ev.items() if k != "time_cov_sorted"}
    json.dump({"method": "imitation", "scenario": cfg["scenario"]["name"], "seed": a.seed,
               "teacher": il["teacher"], "wall_time_min": round((time.time() - t0) / 60, 2),
               "best_eval": strip}, open(run / "summary.json", "w"), indent=2)
    print(f"\n[OK] IL {cfg['scenario']['name']} seed {a.seed}: best round {best_ev['round']}  "
          f"validation R={best_ev['sum_rate']:.2f} reliable={best_ev['reliable_users']:.2f} "
          f"chg={best_ev['reconf_chunks']:.1f}  wall={(time.time() - t0) / 60:.1f} min  -> {run}")
    return 0


if __name__ == "__main__":
    from runlog import run as _runlog_run
    sys.exit(_runlog_run(main))
