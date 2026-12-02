#!/usr/bin/env python3
"""REGISTRY #21 milestone B2: the B1 network plus K label-free seismic feature channels at every well and query.

Trained on prior v5 (prior v4 maps + feature channels whose informativeness is random per map), initialised from the
B1 checkpoint with the new input weights at zero (so training starts exactly at B1).

  python pfn21.py train --init B1/pfn.pt --out run21 [--steps N] [--device cuda]
  python pfn21.py synth --ckpt run21/pfn.pt --b1 B1/pfn.pt          # held-out prior v5 tasks: B2 vs B1 vs indicator kriging
  python pfn21.py eval  --ckpt run21/pfn.pt --inputs eval21_SURVEY.json --out export.json
"""
import argparse, json, math, sys, time
from pathlib import Path
import numpy as np
import torch
import torch.nn as nn
sys.path.insert(0, str(Path(__file__).resolve().parent))
import prior4, prior5, pfn20  # noqa: E402
from pfn20 import D, NQ, BATCH, LR, MAX_WELLS, NFREQ, fourier  # noqa: E402

STEPS, SEED, K = 20000, 1, prior5.K


def sample_task(rng, n):
    """prior v4 map + v5 features; wells random or clustered (as B1); returns well/query positions, net, features, y."""
    T, S = prior4.sample_map(rng); G = prior4.G
    a = rng.uniform(0.5, 1.0); ext = np.array([1.0, a]) if rng.random() < 0.5 else np.array([a, 1.0])
    Fm, rho = prior5.sample_features(rng, T, ext)
    def draw(k):
        return np.column_stack([rng.uniform(0, ext[0], k), rng.uniform(0, ext[1], k)])
    if rng.random() < 0.5:
        w = draw(n)
    else:
        cand = draw(4000); ij = np.minimum((cand * G).astype(int), G - 1); p = T[ij[:, 0], ij[:, 1]] + 0.2; p /= p.sum()
        cen = cand[rng.choice(4000, rng.integers(1, 6), p=p)]; sd = np.exp(rng.uniform(np.log(0.02), np.log(0.2)))
        w = np.clip(cen[rng.integers(len(cen), size=n)] + rng.normal(0, sd, (n, 2)), 0, ext - 1e-6)
    q = draw(NQ)
    wi = np.minimum((w * G).astype(int), G - 1); qi = np.minimum((q * G).astype(int), G - 1)
    f32 = np.float32
    return (w.astype(f32), T[wi[:, 0], wi[:, 1]].astype(f32), Fm[:, wi[:, 0], wi[:, 1]].T.astype(f32),
            q.astype(f32), Fm[:, qi[:, 0], qi[:, 1]].T.astype(f32), S[qi[:, 0], qi[:, 1]].astype(f32), f32(rho))


class Tasks(torch.utils.data.IterableDataset):
    offset = 0

    def __iter__(self):
        info = torch.utils.data.get_worker_info(); wid = info.id if info else 0
        rng = np.random.default_rng([SEED, wid, self.offset])
        while True:
            n = int(np.exp(rng.uniform(0, np.log(MAX_WELLS))))
            b = [sample_task(rng, n) for _ in range(BATCH)]
            yield tuple(torch.from_numpy(np.stack(x)) for x in zip(*b))


class PFN21(pfn20.PFN):
    def __init__(self):
        super().__init__()
        self.well_feat = nn.Linear(K, D, bias=False); self.query_feat = nn.Linear(K, D, bias=False)
        nn.init.zeros_(self.well_feat.weight); nn.init.zeros_(self.query_feat.weight)

    def forward(self, w, net, wf, q, qf):
        feats = torch.stack([net.clamp(max=4) / 4, (net >= 1).float()], -1)
        tw = self.well_in(torch.cat([fourier(w), feats], -1)) + self.well_feat(wf.clamp(-5, 5))
        tq = self.query_in(fourier(q)) + self.qtag + self.query_feat(qf.clamp(-5, 5))
        n = tw.shape[1]; Q = tq.shape[1]
        mask = torch.ones(n + Q, n + Q, dtype=torch.bool, device=w.device); mask[:, :n] = False
        h = self.enc(torch.cat([tw, tq], 1), mask=mask)
        return self.out(h[:, n:])[..., 0]


def train(a):
    torch.manual_seed(SEED); dev = a.device; model = PFN21()
    model.load_state_dict(torch.load(a.init, map_location="cpu")["model"], strict=False); model.to(dev)
    steps = a.steps or STEPS
    opt = torch.optim.AdamW(model.parameters(), lr=LR, weight_decay=0.01)
    sched = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: min(1, (s + 1) / 1000) * 0.5 * (1 + math.cos(math.pi * min(s, steps) / steps)))
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True); log = open(out / "train_log.txt", "a"); t0 = time.time(); hist = []; start = 0
    if (out / "pfn.pt").exists():
        ck = torch.load(out / "pfn.pt", map_location=dev); model.load_state_dict(ck["model"]); start = ck["step"]
        opt.load_state_dict(ck["opt"]); sched.load_state_dict(ck["sched"])
        log.write(f"resumed at step {start}\n"); print("resumed at step", start, flush=True)
        if start >= steps: return
    ds = Tasks(); ds.offset = start
    dl = torch.utils.data.DataLoader(ds, batch_size=None, num_workers=a.workers, persistent_workers=a.workers > 0)
    bce = nn.BCEWithLogitsLoss()
    for step, (w, net, wf, q, qf, y, rho) in enumerate(dl, start + 1):
        loss = bce(model(w.to(dev), net.to(dev), wf.to(dev), q.to(dev), qf.to(dev)), y.to(dev))
        opt.zero_grad(); loss.backward(); torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0); opt.step(); sched.step(); hist.append(loss.item())
        if step % 250 == 0 or step == steps:
            msg = f"step {step}: BCE {np.mean(hist[-250:]):.4f} ({time.time() - t0:.0f} s)"; print(msg, flush=True); log.write(msg + "\n"); log.flush()
        if step % 2500 == 0 or step == steps:
            torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "sched": sched.state_dict(), "step": step}, out / "pfn.pt.tmp"); (out / "pfn.pt.tmp").replace(out / "pfn.pt")
        if step >= steps:
            break
    json.dump({"steps": steps, "resumed_from": start, "final_bce": float(np.mean(hist[-250:])), "runtime_s": round(time.time() - t0)}, open(out / "meta.json", "w"))


def synth(a):
    m2 = PFN21(); m2.load_state_dict(torch.load(a.ckpt, map_location="cpu")["model"]); m2.eval()
    m1 = pfn20.PFN(); m1.load_state_dict(torch.load(a.b1, map_location="cpu")["model"]); m1.eval()
    rng = np.random.default_rng([SEED, 999]); res = {}
    for n in [5, 15, 40, 300]:
        rows = []
        for _ in range(a.n_tasks):
            w, net, wf, q, qf, y, rho = sample_task(rng, n); t = lambda x: torch.tensor(x)[None]
            with torch.no_grad():
                p2 = torch.sigmoid(m2(t(w), t(net), t(wf), t(q), t(qf)))[0].numpy(); p1 = torch.sigmoid(m1(t(w), t(net), t(q)))[0].numpy()
            pk = pfn20.ik_predict(w.astype(float), (net >= 1).astype(float), q.astype(float))
            rows.append((float(rho), ((p2 - y) ** 2).mean(), ((p1 - y) ** 2).mean(), ((pk - y) ** 2).mean()))
        r = np.array(rows); out = {}
        for lab, sel in [("all", r[:, 0] >= 0), ("rho=0", r[:, 0] == 0), ("0<rho<0.3", (r[:, 0] > 0) & (r[:, 0] < 0.3)), ("rho>=0.3", r[:, 0] >= 0.3)]:
            if sel.any():
                out[lab] = {"n": int(sel.sum()), "B2": float(r[sel, 1].mean()), "B1": float(r[sel, 2].mean()), "ik": float(r[sel, 3].mean())}
        res[n] = out
        print(f"{n:3d} wells: " + "  ".join(f"{k} (n={v['n']}): B2 {v['B2']:.4f} B1 {v['B1']:.4f} ik {v['ik']:.4f}" for k, v in out.items()), flush=True)
    json.dump(res, open(Path(a.ckpt).parent / "synth_check.json", "w"), indent=1)


def evaluate(a):
    """inputs: eval20-style JSON plus 'feat_wells' {key: [[K floats] per well]} and 'feat_cands' {fold: [[K] per candidate]}."""
    model = PFN21(); model.load_state_dict(torch.load(a.ckpt, map_location="cpu")["model"]); model.eval()
    inp = json.load(open(a.inputs)); M, H = inp["M"], inp["H"]; exp = {}
    for key, r in inp["wells"].items():
        fo = key.split("_f")[1]; c = inp["folds"][fo]; t = lambda x: torch.tensor(np.asarray(x), dtype=torch.float32)[None]
        w = t(np.column_stack([r["il"], r["xl"]]) / M); net = t(np.array(r["cnt"]) / H); q = t(np.column_stack([c["c_il"], c["c_xl"]]) / M)
        with torch.no_grad():
            p = torch.sigmoid(model(w, net, t(inp["feat_wells"][key]), q, t(inp["feat_cands"][fo])))[0].numpy()
        exp[f"{a.name}_{key}"] = {"n": len(c["c_il"]), "il0": c["c_il"][0], "xl0": c["c_xl"][0], "p": [round(float(x), 4) for x in p]}
    json.dump(exp, open(a.out, "w"), separators=(",", ":")); print("wrote", len(exp), "runs to", a.out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["train", "synth", "eval"])
    ap.add_argument("--out"); ap.add_argument("--init"); ap.add_argument("--steps", type=int, default=0); ap.add_argument("--device", default="cpu")
    ap.add_argument("--workers", type=int, default=2); ap.add_argument("--ckpt"); ap.add_argument("--b1"); ap.add_argument("--n-tasks", type=int, default=100)
    ap.add_argument("--inputs"); ap.add_argument("--name", default="pfn21")
    a = ap.parse_args(); {"train": train, "synth": synth, "eval": evaluate}[a.cmd](a)
