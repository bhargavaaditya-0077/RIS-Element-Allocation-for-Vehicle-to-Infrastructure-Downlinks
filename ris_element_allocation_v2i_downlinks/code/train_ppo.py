"""PPO training, with or without warm start, and the rule + PPO hybrid (--hybrid).

    python train_ppo.py --config configs/s3.yaml --seed 1 --run-dir runs/s3/ppo_seed1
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
from environment.ris_v2i_env import EnvConfig, RISEnv
from agent.networks import AttnDQNAgent
from train import agent_policy, eval_window, load_widened, make_agent_config, select_score, setup_torch


def heads(net, x: torch.Tensor):
    """Advantages A (B, U+1) and value V (B,) of AttnQNet (same code path as its forward)."""
    B, N, Fu, G = x.shape[0], net.N, net.Fu, net.G
    u = x[:, : N * Fu].reshape(B, N, Fu)
    g = x[:, N * Fu: N * Fu + G]
    z = net.embed(u) + net.gembed(g).unsqueeze(1)
    bias = None
    if net.edge is not None:
        e = x[:, N * Fu + G:].reshape(B, N, N, 1)
        bias = net.edge(e).view(B, N, N, net.L, net.h).permute(3, 0, 4, 1, 2)
    for l, blk in enumerate(net.blocks):
        z = blk(z, bias[l].contiguous() if bias is not None else None)
    z = net.ln(z)
    pooled = torch.cat([z.mean(1), z.amax(1)], dim=-1)
    A = net.adv_user(z).squeeze(-1)
    if net.adv_cancel is not None:
        A = torch.cat([A, net.adv_cancel(pooled)], dim=-1)
    return A, net.value(pooled).squeeze(-1)


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--config", required=True)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--episodes", type=int, default=None)
    p.add_argument("--run-dir", required=True)
    p.add_argument("--set", nargs="*", default=[])
    p.add_argument("--hybrid", action="store_true",
                   help="hybrid: choose only between the rule's proposal and last frame's owner")
    a = p.parse_args()
    cfg = load_config(a.config, a.set)
    cfg["seed"] = a.seed
    setup_torch(a.seed)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    env_cfg = EnvConfig.from_yaml(cfg)
    t_cfg, pc = cfg["training"], cfg["ppo"]
    B = int(t_cfg["num_envs"])
    n_ep = a.episodes or int(pc["episodes"])
    n_rounds = max(1, math.ceil(n_ep / B))
    env = RISEnv(env_cfg, B, device, a.seed)
    agent = AttnDQNAgent(make_agent_config(cfg, env_cfg, device, 1), a.seed)
    net = agent.online
    if t_cfg.get("init_ckpt"):
        load_widened(net, torch.load(t_cfg["init_ckpt"], map_location="cpu")["online"])
    opt = torch.optim.Adam(net.parameters(), lr=float(pc["learning_rate"]))
    gam, lam, clip = float(pc["gamma"]), float(pc["gae_lambda"]), float(pc["clip"])
    ent_c, vf_c = float(pc["entropy"]), float(pc["value_coef"])
    epochs, mb = int(pc["epochs"]), int(pc["minibatch"])
    tgt = cfg["targets"]
    method, rule = "ppo", None
    pick_mask = lambda e, o, m: m
    eval_pol = agent_policy(agent)
    if a.hybrid:
        from hybrid import default_rule, hybrid_policy, restrict_mask
        method, rule = "hybrid", default_rule(cfg, env_cfg)
        pick_mask = lambda e, o, m: restrict_mask(e, o, m, rule)
        eval_pol = hybrid_policy(agent, rule)
    run = Path(a.run_dir).resolve()
    (run / "checkpoints").mkdir(parents=True, exist_ok=True)
    with open(run / "config_used.yaml", "w", encoding="utf-8") as f:
        yaml.safe_dump(cfg, f, sort_keys=False)
    log = open(run / "train_log.csv", "w", newline="", encoding="utf-8")
    wr = csv.writer(log)
    wr.writerow(["round", "pg_loss", "v_loss", "entropy", "train_sum_rate", "eval_sum_rate",
                 "eval_reliable", "eval_reconf", "wall_s"])
    best, best_ev, t0 = -1e9, None, time.time()
    best_ret = -1e9
    eval_every = max(1, int(t_cfg["eval_every_rounds"]) * 3)
    label = "HYBRID" if a.hybrid else "PPO"
    print(f"[INFO] {label} {cfg['scenario']['name']} seed={a.seed} rounds={n_rounds} "
          f"({n_rounds * B} episodes) device={agent.device}"
          + (f"  rule={rule} (actions: rule proposal or keep last owner)" if a.hybrid else ""))
    pbar = tqdm(range(1, n_rounds + 1), desc=f"{label} {cfg['scenario']['name']} s{a.seed}", unit="rnd")
    for rnd in pbar:
        env.new_frame()
        obs = env.reset_episode()
        O, M, Aa, LP, V, Rw = [], [], [], [], [], []
        done = False
        net.eval()
        with torch.no_grad():
            while not done:
                mask = pick_mask(env, obs, env.action_mask())
                adv, v = heads(net, obs)
                dist = torch.distributions.Categorical(logits=adv.masked_fill(~mask, float("-inf")))
                act = dist.sample()
                O.append(obs); M.append(mask); Aa.append(act); LP.append(dist.log_prob(act)); V.append(v)
                obs, rew, done, _ = env.step(act)
                Rw.append(rew.float())
        env.end_frame()
        T = len(Rw)
        R, Vv = torch.stack(Rw), torch.stack(V)
        advs = torch.zeros_like(R)
        last = torch.zeros(B, device=R.device)
        for t in reversed(range(T)):
            nv = Vv[t + 1] if t + 1 < T else torch.zeros(B, device=R.device)
            delta = R[t] + gam * nv - Vv[t]
            last = delta + gam * lam * last
            advs[t] = last
        ret = advs + Vv
        Ob, Mb, Ab = torch.stack(O).flatten(0, 1), torch.stack(M).flatten(0, 1), torch.stack(Aa).flatten()
        LPb, AdvB, RetB = torch.stack(LP).flatten(), advs.flatten(), ret.flatten()
        AdvB = (AdvB - AdvB.mean()) / (AdvB.std() + 1e-8)
        net.train()
        n = Ob.shape[0]
        pl = vl = en = 0.0
        k = 0
        for _ in range(epochs):
            perm = torch.randperm(n, device=Ob.device)
            for s in range(0, n, mb):
                j = perm[s:s + mb]
                adv, v = heads(net, Ob[j])
                dist = torch.distributions.Categorical(logits=adv.masked_fill(~Mb[j], float("-inf")))
                lp = dist.log_prob(Ab[j])
                ratio = torch.exp(lp - LPb[j])
                pg = -torch.min(ratio * AdvB[j], ratio.clamp(1 - clip, 1 + clip) * AdvB[j]).mean()
                vloss = F.smooth_l1_loss(v, RetB[j])
                ent = dist.entropy().mean()
                loss = pg + vf_c * vloss - ent_c * ent
                opt.zero_grad(set_to_none=True)
                loss.backward()
                torch.nn.utils.clip_grad_norm_(net.parameters(), float(pc["grad_clip_norm"]))
                opt.step()
                pl += pg.item(); vl += vloss.item(); en += ent.item(); k += 1
        row = [rnd, round(pl / k, 4), round(vl / k, 4), round(en / k, 4),
               round(env.sum_rate.mean().item(), 3), "", "", "", round(time.time() - t0, 1)]
        if rnd % eval_every == 0 or rnd == n_rounds:
            net.eval()
            ev = eval_window(cfg, env_cfg, device, eval_pol)
            row[5:8] = [round(ev["sum_rate"], 3), round(ev["reliable_users"], 2), round(ev["reconf_chunks"], 1)]
            sc = select_score(ev, tgt)
            if sc > best:
                best, best_ev = sc, {**ev, "round": rnd}
                agent.target.load_state_dict(net.state_dict())
                agent.save(run / "checkpoints" / "best.pt", {"env_cfg": env_cfg.to_dict(), "round": rnd,
                                                              "method": method, "hybrid_rule": rule})
            if ev["return_G"] > best_ret:
                best_ret = ev["return_G"]
                agent.target.load_state_dict(net.state_dict())
                agent.save(run / "checkpoints" / "best_return.pt", {"env_cfg": env_cfg.to_dict(), "round": rnd,
                                                                     "method": method, "hybrid_rule": rule})
            pbar.set_postfix_str(f"H={row[3]:.2f} R={ev['sum_rate']:.1f} rel={ev['reliable_users']:.1f} best@{best_ev['round']}")
        wr.writerow(row); log.flush()
    log.close()
    strip = {k: v for k, v in best_ev.items() if k != "time_cov_sorted"}
    json.dump({"method": method, "hybrid_rule": rule, "scenario": cfg["scenario"]["name"], "seed": a.seed,
               "episodes": n_rounds * B, "wall_time_min": round((time.time() - t0) / 60, 2),
               "best_eval": strip}, open(run / "summary.json", "w"), indent=2)
    print(f"\n[OK] {label} {cfg['scenario']['name']} seed {a.seed}: best round {best_ev['round']}  "
          f"validation R={best_ev['sum_rate']:.2f} reliable={best_ev['reliable_users']:.2f} "
          f"chg={best_ev['reconf_chunks']:.1f}  wall={(time.time() - t0) / 60:.1f} min  -> {run}")
    return 0


if __name__ == "__main__":
    from runlog import run as _runlog_run
    sys.exit(_runlog_run(main))
