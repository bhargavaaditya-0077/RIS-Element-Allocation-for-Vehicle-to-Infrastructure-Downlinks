"""Networks of the learners.

Transformer over one token per user plus a global token, with dueling heads (DDQN); variants: a plain dueling MLP
(diagnostic) and noisy heads (Rainbow-style DQN). The PPO and imitation learners use the same encoder.
"""
from __future__ import annotations

import copy
import math
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any, Dict, Optional, Tuple

import torch
import torch.nn as nn
import torch.nn.functional as F


@dataclass
class AttnDQNConfig:
    n_users: int
    n_user_feats: int
    n_global_feats: int
    include_cancellation: bool = True
    edge_features: bool = True
    d_model: int = 128
    n_heads: int = 4
    n_layers: int = 3
    ff_mult: int = 2
    learning_rate: float = 3e-4
    lr_min: float = 3e-5
    total_updates: int = 100_000
    gamma: float = 0.99
    n_step: int = 8
    tau: float = 0.005
    grad_clip_norm: float = 10.0
    device: str = "cuda"
    arch: str = "transformer"
    mlp_hidden: int = 512


class NoisyLinear(nn.Module):
    """Factorised Gaussian noisy layer (Fortunato et al., ICLR 2018), sigma0 = 0.5.
    Noise is used in training mode only; eval mode uses the mean weights."""

    def __init__(self, n_in: int, n_out: int, sigma0: float = 0.5):
        super().__init__()
        self.in_features, self.out_features = n_in, n_out
        bound = 1.0 / math.sqrt(n_in)
        self.weight_mu = nn.Parameter(torch.empty(n_out, n_in).uniform_(-bound, bound))
        self.weight_sigma = nn.Parameter(torch.full((n_out, n_in), sigma0 / math.sqrt(n_in)))
        self.bias_mu = nn.Parameter(torch.empty(n_out).uniform_(-bound, bound))
        self.bias_sigma = nn.Parameter(torch.full((n_out,), sigma0 / math.sqrt(n_in)))
        self.register_buffer("eps_in", torch.zeros(n_in))
        self.register_buffer("eps_out", torch.zeros(n_out))
        self.reset_noise()

    @staticmethod
    def _f(x: torch.Tensor) -> torch.Tensor:
        return x.sign() * x.abs().sqrt()

    @torch.no_grad()
    def reset_noise(self) -> None:
        self.eps_in.copy_(self._f(torch.randn_like(self.eps_in)))
        self.eps_out.copy_(self._f(torch.randn_like(self.eps_out)))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        if self.training:
            w = self.weight_mu + self.weight_sigma * torch.outer(self.eps_out, self.eps_in)
            b = self.bias_mu + self.bias_sigma * self.eps_out
            return F.linear(x, w, b)
        return F.linear(x, self.weight_mu, self.bias_mu)


def make_noisy(net: nn.Module) -> nn.Module:
    """Rainbow-style: the last layer of every output head (user advantage, 'off' advantage,
    value) becomes a NoisyLinear layer (exploration without epsilon)."""
    for name in ("adv_user", "adv_cancel", "value"):
        head = getattr(net, name, None)
        if head is not None:
            lin = head[-1]
            head[-1] = NoisyLinear(lin.in_features, lin.out_features)
    return net


def reset_noise(net: nn.Module) -> None:
    for m in net.modules():
        if isinstance(m, NoisyLinear):
            m.reset_noise()


class MLPQNet(nn.Module):
    """Plain dueling MLP on the whole flattened state
    (user features, global features, N x N edge features), same outputs as AttnQNet."""

    def __init__(self, cfg: AttnDQNConfig, state_dim: int):
        super().__init__()
        h = cfg.mlp_hidden
        n_act = cfg.n_users + (1 if cfg.include_cancellation else 0)
        self.trunk = nn.Sequential(nn.Linear(state_dim, h), nn.GELU(), nn.LayerNorm(h),
                                   nn.Linear(h, h), nn.GELU(), nn.LayerNorm(h))
        self.adv = nn.Sequential(nn.Linear(h, h), nn.GELU(), nn.Linear(h, n_act))
        self.value = nn.Sequential(nn.Linear(h, h), nn.GELU(), nn.Linear(h, 1))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        z = self.trunk(x)
        A = self.adv(z)
        return self.value(z) + A - A.mean(dim=-1, keepdim=True)


def state_dim_of(cfg: AttnDQNConfig) -> int:
    return cfg.n_users * cfg.n_user_feats + cfg.n_global_feats + (cfg.n_users ** 2 if cfg.edge_features else 0)


class EdgeBiasBlock(nn.Module):
    def __init__(self, d: int, h: int, ff_mult: int):
        super().__init__()
        assert d % h == 0
        self.h, self.dh = h, d // h
        self.ln1 = nn.LayerNorm(d)
        self.qkv = nn.Linear(d, 3 * d)
        self.proj = nn.Linear(d, d)
        self.ln2 = nn.LayerNorm(d)
        self.ff = nn.Sequential(nn.Linear(d, ff_mult * d), nn.GELU(), nn.Linear(ff_mult * d, d))

    def forward(self, x: torch.Tensor, bias: Optional[torch.Tensor]) -> torch.Tensor:
        B, N, d = x.shape
        qkv = self.qkv(self.ln1(x)).view(B, N, 3, self.h, self.dh).permute(2, 0, 3, 1, 4)
        a = F.scaled_dot_product_attention(qkv[0], qkv[1], qkv[2], attn_mask=bias)
        x = x + self.proj(a.transpose(1, 2).reshape(B, N, d))
        return x + self.ff(self.ln2(x))


class AttnQNet(nn.Module):
    def __init__(self, cfg: AttnDQNConfig):
        super().__init__()
        self.N, self.Fu, self.G = cfg.n_users, cfg.n_user_feats, cfg.n_global_feats
        d, h, L = cfg.d_model, cfg.n_heads, cfg.n_layers
        self.h, self.L = h, L
        self.cancel, self.use_edge = cfg.include_cancellation, cfg.edge_features
        self.embed = nn.Sequential(nn.Linear(self.Fu, d), nn.GELU(), nn.Linear(d, d))
        self.gembed = nn.Linear(self.G, d)
        self.edge = (nn.Sequential(nn.Linear(1, 32), nn.GELU(), nn.Linear(32, L * h))
                     if self.use_edge else None)
        self.blocks = nn.ModuleList([EdgeBiasBlock(d, h, cfg.ff_mult) for _ in range(L)])
        self.ln = nn.LayerNorm(d)
        self.adv_user = nn.Sequential(nn.Linear(d, d), nn.GELU(), nn.Linear(d, 1))
        self.value = nn.Sequential(nn.Linear(2 * d, d), nn.GELU(), nn.Linear(d, 1))
        self.adv_cancel = (nn.Sequential(nn.Linear(2 * d, d), nn.GELU(), nn.Linear(d, 1))
                           if self.cancel else None)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        B, N, Fu, G = x.shape[0], self.N, self.Fu, self.G
        u = x[:, : N * Fu].reshape(B, N, Fu)
        g = x[:, N * Fu: N * Fu + G]
        z = self.embed(u) + self.gembed(g).unsqueeze(1)
        bias = None
        if self.edge is not None:
            e = x[:, N * Fu + G:].reshape(B, N, N, 1)
            bias = self.edge(e).view(B, N, N, self.L, self.h).permute(3, 0, 4, 1, 2)
        for l, blk in enumerate(self.blocks):
            z = blk(z, bias[l].contiguous() if bias is not None else None)
        z = self.ln(z)
        pooled = torch.cat([z.mean(1), z.amax(1)], dim=-1)
        A = self.adv_user(z).squeeze(-1)
        if self.adv_cancel is not None:
            A = torch.cat([A, self.adv_cancel(pooled)], dim=-1)
        V = self.value(pooled)
        return V + A - A.mean(dim=-1, keepdim=True)


class NStepGPUReplay:
    """Stores whole synchronized episodes; builds n-step targets on insert."""

    def __init__(self, capacity: int, state_dim: int, action_dim: int,
                 device: torch.device, store_dtype: torch.dtype = torch.float16):
        self.cap, self.device, self.dt = int(capacity), device, store_dtype
        self.s = torch.empty(self.cap, state_dim, dtype=store_dtype, device=device)
        self.s2 = torch.empty(self.cap, state_dim, dtype=store_dtype, device=device)
        self.a = torch.empty(self.cap, dtype=torch.long, device=device)
        self.R = torch.empty(self.cap, device=device)
        self.gn = torch.empty(self.cap, device=device)
        self.m2 = torch.empty(self.cap, action_dim, dtype=torch.bool, device=device)
        self.ptr, self.size = 0, 0

    @torch.no_grad()
    def add_episode(self, obs, acts, rews, masks, gamma: float, n: int) -> None:
        """obs (T+1,B,D), acts (T,B), rews (T,B), masks (T+1,B,A)."""
        T, B = acts.shape
        pad = torch.cat([rews, torch.zeros(n, B, device=rews.device)], dim=0)
        R = torch.zeros(T, B, device=rews.device)
        for j in range(n):
            R += (gamma ** j) * pad[j: j + T]
        t = torch.arange(T, device=rews.device)
        boot = (t + n).clamp(max=T)
        gn = torch.where(boot < T, torch.full_like(t, 1, dtype=torch.float32) * gamma ** n,
                         torch.zeros(T, device=rews.device))
        self._write(obs[:T].reshape(T * B, -1), acts.reshape(-1), R.reshape(-1),
                    obs[boot].reshape(T * B, -1), gn.unsqueeze(1).expand(T, B).reshape(-1),
                    masks[boot].reshape(T * B, -1))

    def _write(self, s, a, R, s2, gn, m2) -> None:
        n = s.shape[0]
        idx = (torch.arange(n, device=self.device) + self.ptr) % self.cap
        self.s[idx] = s.to(self.dt)
        self.s2[idx] = s2.to(self.dt)
        self.a[idx], self.R[idx], self.gn[idx], self.m2[idx] = a, R, gn, m2
        self.ptr = (self.ptr + n) % self.cap
        self.size = min(self.size + n, self.cap)

    def sample(self, bs: int) -> Tuple[torch.Tensor, ...]:
        i = torch.randint(0, self.size, (bs,), device=self.device)
        return (self.s[i].float(), self.a[i], self.R[i], self.s2[i].float(),
                self.gn[i], self.m2[i])


class PrioritizedNStepReplay(NStepGPUReplay):
    """Proportional prioritised replay (Schaul et al., ICLR 2016) on the n-step buffer.
    p stores priority^alpha; new transitions get the current maximum."""

    def __init__(self, capacity: int, state_dim: int, action_dim: int, device: torch.device,
                 store_dtype: torch.dtype = torch.float16, alpha: float = 0.6, eps: float = 1e-3):
        super().__init__(capacity, state_dim, action_dim, device, store_dtype)
        self.alpha, self.eps = float(alpha), float(eps)
        self.p = torch.zeros(self.cap, device=device)
        self.max_p = 1.0

    def _write(self, s, a, R, s2, gn, m2) -> None:
        n = s.shape[0]
        idx = (torch.arange(n, device=self.device) + self.ptr) % self.cap
        super()._write(s, a, R, s2, gn, m2)
        self.p[idx] = self.max_p

    def sample_per(self, bs: int, beta: float):
        pr = self.p[: self.size]
        i = torch.multinomial(pr, bs, replacement=True)
        P = pr[i] / pr.sum()
        w = (self.size * P).pow(-beta)
        w = w / w.max()
        return (self.s[i].float(), self.a[i], self.R[i], self.s2[i].float(), self.gn[i], self.m2[i]), i, w

    @torch.no_grad()
    def update_priorities(self, i: torch.Tensor, td_abs: torch.Tensor) -> None:
        pa = (td_abs.float() + self.eps).pow(self.alpha)
        self.p[i] = pa
        self.max_p = max(self.max_p, float(pa.max()))


class AttnDQNAgent:
    def __init__(self, cfg: AttnDQNConfig, seed: int = 0):
        self.cfg = cfg
        dev = cfg.device if (cfg.device != "cuda" or torch.cuda.is_available()) else "cpu"
        self.device = torch.device(dev)
        torch.manual_seed(seed)
        net = MLPQNet(cfg, state_dim_of(cfg)) if cfg.arch == "mlp" else AttnQNet(cfg)
        if cfg.arch == "noisy":
            make_noisy(net)
        self.online = net.to(self.device)
        self.target = copy.deepcopy(self.online).requires_grad_(False)
        self.action_dim = cfg.n_users + (1 if cfg.include_cancellation else 0)
        try:
            self.opt = torch.optim.AdamW(self.online.parameters(), lr=cfg.learning_rate,
                                         weight_decay=1e-5, fused=self.device.type == "cuda")
        except (TypeError, RuntimeError):
            self.opt = torch.optim.AdamW(self.online.parameters(), lr=cfg.learning_rate,
                                         weight_decay=1e-5)
        self.sched = torch.optim.lr_scheduler.CosineAnnealingLR(
            self.opt, T_max=max(1, cfg.total_updates), eta_min=cfg.lr_min)
        self._tp = list(self.target.parameters())
        self._op = list(self.online.parameters())
        self.updates = 0

    @torch.no_grad()
    def act(self, obs: torch.Tensor, mask: torch.Tensor, epsilon: float) -> torch.Tensor:
        q = self.online(obs).masked_fill(~mask, float("-inf"))
        a = q.argmax(dim=1)
        if epsilon > 0.0:
            B = obs.shape[0]
            explore = torch.rand(B, device=self.device) < epsilon
            ra = torch.multinomial(mask.float(), 1).squeeze(1)
            a = torch.where(explore, ra, a)
        return a

    def update(self, batch, weights: Optional[torch.Tensor] = None) -> torch.Tensor:
        """weights: importance-sampling weights of prioritised replay (None = uniform replay).
        |TD error| of the batch is kept in self.last_td (new priorities)."""
        s, a, R, s2, gn, m2 = batch
        q = self.online(s).gather(1, a.unsqueeze(1)).squeeze(1)
        with torch.no_grad():
            a2 = self.online(s2).masked_fill(~m2, float("-inf")).argmax(dim=1, keepdim=True)
            q2 = self.target(s2).gather(1, a2).squeeze(1)
            y = R + gn * q2
        if weights is None:
            loss = F.smooth_l1_loss(q, y)
        else:
            loss = (weights * F.smooth_l1_loss(q, y, reduction="none")).mean()
            self.last_td = (q - y).detach().abs()
        self.opt.zero_grad(set_to_none=True)
        loss.backward()
        nn.utils.clip_grad_norm_(self._op, self.cfg.grad_clip_norm)
        self.opt.step()
        if self.updates < self.cfg.total_updates:
            self.sched.step()
        with torch.no_grad():
            torch._foreach_lerp_(self._tp, self._op, self.cfg.tau)
        if self.cfg.arch == "noisy":
            reset_noise(self.online)
            reset_noise(self.target)
        self.updates += 1
        return loss.detach()

    def lr(self) -> float:
        return float(self.opt.param_groups[0]["lr"])

    def save(self, path: str | Path, extra: Dict[str, Any] | None = None) -> None:
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        torch.save({"online": self.online.state_dict(),
                    "target": self.target.state_dict(),
                    "updates": self.updates,
                    "agent_cfg": asdict(self.cfg),
                    **(extra or {})}, path)

    @classmethod
    def from_checkpoint(cls, path: str | Path, device: str = "cuda") -> Tuple["AttnDQNAgent", Dict[str, Any]]:
        ckpt = torch.load(path, map_location="cpu")
        agent = cls(AttnDQNConfig(**{**ckpt["agent_cfg"], "device": device}))
        agent.online.load_state_dict(ckpt["online"])
        agent.target.load_state_dict(ckpt["target"])
        agent.updates = int(ckpt.get("updates", 0))
        return agent, ckpt
