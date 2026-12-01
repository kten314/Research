#!/usr/bin/env python3
"""REGISTRY #20 milestone B1: wells-only prior-fitted network on geology prior v4.

  python pfn20.py train --out runs/pfn20 [--steps N] [--device cuda]
  python pfn20.py synth --ckpt runs/pfn20/pfn.pt                 # held-out prior tasks vs indicator kriging
  python pfn20.py eval  --ckpt runs/pfn20/pfn.pt --inputs eval20.json --out export.json
"""
import argparse, json, math, sys, time
from pathlib import Path
import numpy as np
import torch
import torch.nn as nn
sys.path.insert(0, str(Path(__file__).resolve().parent))
import prior4  # noqa: E402

# ---- frozen settings (REGISTRY #20) ----
D, LAYERS, HEADS, FF = 128, 6, 4, 256
NQ, BATCH, STEPS, LR, SEED, MAX_WELLS, NFREQ = 512, 16, 30000, 3e-4, 0, 500, 16
FREQS = torch.tensor(np.exp(np.linspace(np.log(1.0), np.log(128.0), NFREQ)) * np.pi, dtype=torch.float32)


# ------------------------------------------------------------------ tasks from the prior
def sample_task(rng, n):
    """one prior map, a rectangle with the survey's aspect, n wells (random or clustered), NQ queries."""
    T, S = prior4.sample_map(rng); G = prior4.G
    a = rng.uniform(0.5, 1.0); ext = np.array([1.0, a]) if rng.random() < 0.5 else np.array([a, 1.0])
    def draw(k):
        return np.column_stack([rng.uniform(0, ext[0], k), rng.uniform(0, ext[1], k)])
    if rng.random() < 0.5:
        w = draw(n)
    else:                                                     # clustered, biased toward thick target
        cand = draw(4000); ij = np.minimum((cand * G).astype(int), G - 1); p = T[ij[:, 0], ij[:, 1]] + 0.2; p /= p.sum()
        cen = cand[rng.choice(4000, rng.integers(1, 6), p=p)]; sd = np.exp(rng.uniform(np.log(0.02), np.log(0.2)))
        w = np.clip(cen[rng.integers(len(cen), size=n)] + rng.normal(0, sd, (n, 2)), 0, ext - 1e-6)
    q = draw(NQ)
    wi = np.minimum((w * G).astype(int), G - 1); qi = np.minimum((q * G).astype(int), G - 1)
    net = T[wi[:, 0], wi[:, 1]]
    return w.astype(np.float32), net.astype(np.float32), q.astype(np.float32), S[qi[:, 0], qi[:, 1]].astype(np.float32)


class Tasks(torch.utils.data.IterableDataset):
    offset = 0                                                    # a resumed run draws a fresh stream (seed includes the start step)

    def __iter__(self):
        info = torch.utils.data.get_worker_info(); wid = info.id if info else 0
        rng = np.random.default_rng([SEED, wid, self.offset])
        while True:
            n = int(np.exp(rng.uniform(0, np.log(MAX_WELLS))))   # 1..500, log-uniform; one n per batch
            b = [sample_task(rng, n) for _ in range(BATCH)]
            yield tuple(torch.from_numpy(np.stack(x)) for x in zip(*b))


# ------------------------------------------------------------------ model
def fourier(xy):
    a = xy[..., None] * FREQS.to(xy.device)                   # (..., 2, F)
    return torch.cat([torch.sin(a), torch.cos(a)], -1).flatten(-2)


class PFN(nn.Module):
    def __init__(self):
        super().__init__()
        self.well_in = nn.Linear(4 * NFREQ + 2, D); self.query_in = nn.Linear(4 * NFREQ, D); self.qtag = nn.Parameter(torch.zeros(D))
        layer = nn.TransformerEncoderLayer(D, HEADS, FF, dropout=0.0, batch_first=True, norm_first=True)
        self.enc = nn.TransformerEncoder(layer, LAYERS)
        self.out = nn.Sequential(nn.LayerNorm(D), nn.Linear(D, D), nn.GELU(), nn.Linear(D, 1))

    def forward(self, w, net, q):
        """w (B,n,2), net (B,n), q (B,Q,2) -> logits (B,Q). Wells attend to wells; queries attend to wells only."""
        feats = torch.stack([net.clamp(max=4) / 4, (net >= 1).float()], -1)
        tw = self.well_in(torch.cat([fourier(w), feats], -1)); tq = self.query_in(fourier(q)) + self.qtag
        n, Q = tw.shape[1], tq.shape[1]
        mask = torch.ones(n + Q, n + Q, dtype=torch.bool, device=w.device); mask[:, :n] = False   # True = blocked
        h = self.enc(torch.cat([tw, tq], 1), mask=mask)
        return self.out(h[:, n:])[..., 0]


# ------------------------------------------------------------------ train
def train(a):
    torch.manual_seed(SEED); dev = a.device; model = PFN().to(dev)
    steps = a.steps or STEPS
    opt = torch.optim.AdamW(model.parameters(), lr=LR, weight_decay=0.01)
    sched = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: min(1, (s + 1) / 1000) * 0.5 * (1 + math.cos(math.pi * min(s, steps) / steps)))
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True); log = open(out / "train_log.txt", "a"); t0 = time.time(); hist = []; start = 0
    if (out / "pfn.pt").exists():                                # resume after an interruption (logged)
        ck = torch.load(out / "pfn.pt", map_location=dev); model.load_state_dict(ck["model"]); start = ck["step"]
        if "opt" in ck: opt.load_state_dict(ck["opt"]); sched.load_state_dict(ck["sched"])
        log.write(f"resumed at step {start}\n"); print("resumed at step", start, flush=True)
        if start >= steps: return
    ds = Tasks(); ds.offset = start
    dl = torch.utils.data.DataLoader(ds, batch_size=None, num_workers=a.workers, persistent_workers=a.workers > 0)
    bce = nn.BCEWithLogitsLoss()
    for step, (w, net, q, y) in enumerate(dl, start + 1):
        loss = bce(model(w.to(dev), net.to(dev), q.to(dev)), y.to(dev))
        opt.zero_grad(); loss.backward(); torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0); opt.step(); sched.step(); hist.append(loss.item())
        if step % 250 == 0 or step == steps:
            msg = f"step {step}: BCE {np.mean(hist[-250:]):.4f} ({time.time() - t0:.0f} s)"; print(msg, flush=True); log.write(msg + "\n"); log.flush()
        if step % 5000 == 0 or step == steps:
            torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "sched": sched.state_dict(), "step": step}, out / "pfn.pt.tmp"); (out / "pfn.pt.tmp").replace(out / "pfn.pt")
        if step >= steps:
            break
    json.dump({"steps": steps, "resumed_from": start, "final_bce": float(np.mean(hist[-250:])), "runtime_s": round(time.time() - t0)}, open(out / "meta.json", "w"))


# ------------------------------------------------------------------ synthetic check vs indicator kriging
def ik_predict(w, ind, q, ranges=(0.01, 0.03, 0.1, 0.3, 1.0), nugget=0.05):
    """ordinary kriging of the indicator, exponential covariance, range chosen by leave-one-out; P clipped to [0, 1]."""
    if len(w) < 3 or ind.min() == ind.max():
        return np.full(len(q), ind.mean())
    def cov(d, r): return (1 - nugget) * np.exp(-d / r) + nugget * (d == 0)
    dww = np.sqrt(((w[:, None] - w[None]) ** 2).sum(-1)); best, br = 1e9, ranges[0]
    for r in ranges:
        K = cov(dww, r); n = len(w); A = np.block([[K, np.ones((n, 1))], [np.ones((1, n)), np.zeros((1, 1))]])
        Ai = np.linalg.pinv(A); err = (Ai[:n, :n] @ np.r_[ind] + Ai[:n, n] * 0) / np.diag(Ai)[:n]   # LOO residuals
        e = float((err ** 2).mean())
        if e < best: best, br = e, r
    n = len(w); K = cov(dww, br); A = np.block([[K, np.ones((n, 1))], [np.ones((1, n)), np.zeros((1, 1))]])
    dqw = np.sqrt(((q[:, None] - w[None]) ** 2).sum(-1)); b = np.column_stack([cov(dqw, br), np.ones(len(q))])
    lam = np.linalg.solve(A + 1e-9 * np.eye(n + 1), b.T).T
    return np.clip(lam[:, :n] @ ind, 0, 1)


def synth(a):
    ck = torch.load(a.ckpt, map_location="cpu"); model = PFN(); model.load_state_dict(ck["model"]); model.eval()
    rng = np.random.default_rng([SEED, 999]); res = {}
    for n in [5, 15, 40, 150, 300]:
        bp, bk, bc = [], [], []
        for _ in range(a.n_tasks):
            w, net, q, y = sample_task(rng, n)
            with torch.no_grad():
                p = torch.sigmoid(model(torch.tensor(w)[None], torch.tensor(net)[None], torch.tensor(q)[None]))[0].numpy()
            pk = ik_predict(w.astype(float), (net >= 1).astype(float), q.astype(float))
            bp.append(((p - y) ** 2).mean()); bk.append(((pk - y) ** 2).mean()); bc.append(((y.mean() - y) ** 2).mean())
        res[n] = {"pfn": float(np.mean(bp)), "indicator_kriging": float(np.mean(bk)), "oracle_constant": float(np.mean(bc))}
        print(f"{n:3d} wells: PFN Brier {np.mean(bp):.4f}   indicator kriging {np.mean(bk):.4f}   true-base-rate constant {np.mean(bc):.4f}", flush=True)
    json.dump(res, open(Path(a.ckpt).parent / "synth_check.json", "w"), indent=1)


# ------------------------------------------------------------------ real evaluation (inputs prepared by eval20_inputs.py)
def evaluate(a):
    ck = torch.load(a.ckpt, map_location="cpu"); model = PFN(); model.load_state_dict(ck["model"]); model.eval()
    inp = json.load(open(a.inputs)); M, H = inp["M"], inp["H"]; exp = {}
    for key, r in inp["wells"].items():
        c = inp["folds"][key.split("_f")[1]]
        w = torch.tensor(np.column_stack([r["il"], r["xl"]]) / M, dtype=torch.float32)[None]
        net = torch.tensor(np.array(r["cnt"]) / H, dtype=torch.float32)[None]
        q = torch.tensor(np.column_stack([c["c_il"], c["c_xl"]]) / M, dtype=torch.float32)[None]
        with torch.no_grad():
            p = torch.sigmoid(model(w, net, q))[0].numpy()
        exp[f"{a.name}_{key}"] = {"n": len(c["c_il"]), "il0": c["c_il"][0], "xl0": c["c_xl"][0], "p": [round(float(x), 4) for x in p]}
    json.dump(exp, open(a.out, "w"), separators=(",", ":")); print("wrote", len(exp), "runs to", a.out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["train", "synth", "eval"])
    ap.add_argument("--out"); ap.add_argument("--steps", type=int, default=0); ap.add_argument("--device", default="cpu")
    ap.add_argument("--workers", type=int, default=2); ap.add_argument("--ckpt"); ap.add_argument("--n-tasks", type=int, default=100)
    ap.add_argument("--inputs"); ap.add_argument("--name", default="pfn20")
    a = ap.parse_args(); {"train": train, "synth": synth, "eval": evaluate}[a.cmd](a)
