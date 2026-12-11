#!/usr/bin/env python3
"""REGISTRY #23 (B2 redesign): wells + label-free seismic features, trained FROM SCRATCH on a bank of prior-v5 maps.

  python pfn23.py bank  --out bank23 --maps 60000 [--procs 4]     # pre-generate prior v5 maps (points, net, success, features)
  python pfn23.py train --bank bank23 --out run23 [--device cuda]
  python pfn23.py check --ckpt run23/pfn.pt --b1 B1.pt             # learning check on fresh prior v5 tasks (gate before any real eval)
  python pfn23.py eval  --ckpt run23/pfn.pt --inputs eval21_SURVEY.json --out export.json
"""
import argparse, json, math, sys, time
from pathlib import Path
import numpy as np
import torch
import torch.nn as nn
sys.path.insert(0, str(Path(__file__).resolve().parent))
import prior4, prior5, pfn20, pfn21  # noqa: E402
from pfn20 import D, NQ, BATCH, LR, MAX_WELLS, NFREQ, fourier  # noqa: E402

STEPS, SEED, K, P = 30000, 2, prior5.K, 2048        # P points stored per bank map


# ------------------------------------------------------------------ bank
def bank_map(seed):
    """one prior v5 map -> P uniform points in its survey rectangle: xy, net, success, features; plus ext and rho."""
    rng = np.random.default_rng([SEED, 7, seed]); G = prior4.G
    T, S = prior4.sample_map(rng)
    a = rng.uniform(0.5, 1.0); ext = np.array([1.0, a]) if rng.random() < 0.5 else np.array([a, 1.0])
    Fm, rho = prior5.sample_features(rng, T, ext)
    xy = np.column_stack([rng.uniform(0, ext[0], P), rng.uniform(0, ext[1], P)]); ij = np.minimum((xy * G).astype(int), G - 1)
    return (xy.astype(np.float16), T[ij[:, 0], ij[:, 1]].astype(np.float16), S[ij[:, 0], ij[:, 1]].astype(np.uint8),
            Fm[:, ij[:, 0], ij[:, 1]].T.astype(np.float16), ext.astype(np.float32), np.float32(rho))


def _bank_chunk(args):
    out, lo, hi = args
    xy = np.lib.format.open_memmap(f"{out}/xy.npy", "r+"); net = np.lib.format.open_memmap(f"{out}/net.npy", "r+")
    s = np.lib.format.open_memmap(f"{out}/s.npy", "r+"); f = np.lib.format.open_memmap(f"{out}/f.npy", "r+")
    meta = np.lib.format.open_memmap(f"{out}/meta.npy", "r+")
    for m in range(lo, hi):
        a, b, c, d, e, r = bank_map(m); xy[m], net[m], s[m], f[m] = a, b, c, d; meta[m] = (e[0], e[1], r)
    for x in (xy, net, s, f, meta): x.flush()
    return hi - lo


def make_bank(a):
    import multiprocessing as mp
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True); M = a.maps; t0 = time.time()
    for name, shape, dt in [("xy", (M, P, 2), np.float16), ("net", (M, P), np.float16), ("s", (M, P), np.uint8), ("f", (M, P, K), np.float16), ("meta", (M, 3), np.float32)]:
        np.lib.format.open_memmap(out / f"{name}.npy", "w+", dt, shape)
    step = 500; jobs = [(str(out), lo, min(lo + step, M)) for lo in range(0, M, step)]
    with mp.Pool(a.procs) as pool:
        done = 0
        for k in pool.imap_unordered(_bank_chunk, jobs):
            done += k; print(f"bank {done}/{M} maps ({time.time() - t0:.0f} s)", flush=True)
    json.dump({"maps": M, "points": P, "seconds": round(time.time() - t0)}, open(out / "bank.json", "w"))


class BankTasks(torch.utils.data.IterableDataset):
    """tasks drawn from bank maps: n wells (uniform or clustered toward thick target, as B1) and NQ queries, disjoint points."""
    offset = 0

    def __init__(self, bank):
        self.bank = bank

    def __iter__(self):
        info = torch.utils.data.get_worker_info(); wid = info.id if info else 0
        rng = np.random.default_rng([SEED, wid, self.offset])
        xy = np.load(f"{self.bank}/xy.npy", mmap_mode="r"); net = np.load(f"{self.bank}/net.npy", mmap_mode="r")
        s = np.load(f"{self.bank}/s.npy", mmap_mode="r"); f = np.load(f"{self.bank}/f.npy", mmap_mode="r"); M = xy.shape[0]
        while True:
            n = int(np.exp(rng.uniform(0, np.log(MAX_WELLS)))); out = []
            for _ in range(BATCH):
                m = rng.integers(M); X = np.asarray(xy[m], np.float32); T = np.asarray(net[m], np.float32)
                if rng.random() < 0.5:
                    perm = rng.permutation(P); wi, qi = perm[:n], perm[n:n + NQ]
                else:
                    cen = X[rng.choice(P, rng.integers(1, 6), p=(T + 0.2) / (T + 0.2).sum())]; sd = np.exp(rng.uniform(np.log(0.02), np.log(0.2)))
                    d2 = ((X[:, None] - cen[None]) ** 2).sum(-1).min(1); wgt = np.exp(-d2 / (2 * sd * sd)) + 1e-12
                    wi = rng.choice(P, n, replace=False, p=wgt / wgt.sum()); rest = np.setdiff1d(np.arange(P), wi); qi = rng.choice(rest, NQ, replace=False)
                F = np.asarray(f[m], np.float32); S = np.asarray(s[m], np.float32)
                out.append((X[wi], T[wi], F[wi], X[qi], F[qi], S[qi]))
            yield tuple(torch.from_numpy(np.stack(x)) for x in zip(*out))


class PFN23(pfn20.PFN):
    """B1 architecture; features enter every well and query token through a 2-layer MLP (trained from scratch)."""
    def __init__(self):
        super().__init__()
        self.well_feat = nn.Sequential(nn.Linear(K, D), nn.GELU(), nn.Linear(D, D))
        self.query_feat = nn.Sequential(nn.Linear(K, D), nn.GELU(), nn.Linear(D, D))

    def forward(self, w, net, wf, q, qf):
        feats = torch.stack([net.clamp(max=4) / 4, (net >= 1).float()], -1)
        tw = self.well_in(torch.cat([fourier(w), feats], -1)) + self.well_feat(wf.clamp(-5, 5))
        tq = self.query_in(fourier(q)) + self.qtag + self.query_feat(qf.clamp(-5, 5))
        n = tw.shape[1]; Q = tq.shape[1]
        mask = torch.ones(n + Q, n + Q, dtype=torch.bool, device=w.device); mask[:, :n] = False
        return self.out(self.enc(torch.cat([tw, tq], 1), mask=mask)[:, n:])[..., 0]


def train(a):
    torch.manual_seed(SEED); dev = a.device; model = PFN23().to(dev); steps = a.steps or STEPS
    opt = torch.optim.AdamW(model.parameters(), lr=LR, weight_decay=0.01)
    sched = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: min(1, (s + 1) / 1000) * 0.5 * (1 + math.cos(math.pi * min(s, steps) / steps)))
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True); log = open(out / "train_log.txt", "a"); t0 = time.time(); hist = []; start = 0
    if (out / "pfn.pt").exists():
        ck = torch.load(out / "pfn.pt", map_location=dev); model.load_state_dict(ck["model"]); start = ck["step"]
        opt.load_state_dict(ck["opt"]); sched.load_state_dict(ck["sched"]); log.write(f"resumed at step {start}\n"); print("resumed at step", start, flush=True)
        if start >= steps: return
    ds = BankTasks(a.bank); ds.offset = start
    dl = torch.utils.data.DataLoader(ds, batch_size=None, num_workers=a.workers, persistent_workers=a.workers > 0)
    bce = nn.BCEWithLogitsLoss()
    for step, (w, net, wf, q, qf, y) in enumerate(dl, start + 1):
        loss = bce(model(w.to(dev), net.to(dev), wf.to(dev), q.to(dev), qf.to(dev)), y.to(dev))
        opt.zero_grad(); loss.backward(); torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0); opt.step(); sched.step(); hist.append(loss.item())
        if step % 250 == 0 or step == steps:
            msg = f"step {step}: BCE {np.mean(hist[-250:]):.4f} ({time.time() - t0:.0f} s)"; print(msg, flush=True); log.write(msg + "\n"); log.flush()
        if step % 2500 == 0 or step == steps:
            torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "sched": sched.state_dict(), "step": step}, out / "pfn.pt.tmp"); (out / "pfn.pt.tmp").replace(out / "pfn.pt")
        if step >= steps:
            break
    json.dump({"steps": steps, "resumed_from": start, "final_bce": float(np.mean(hist[-250:])), "runtime_s": round(time.time() - t0)}, open(out / "meta.json", "w"))


def check(a):
    """fresh prior v5 tasks (not from the bank; seed [2, 999]); B23 vs B1 vs indicator kriging vs regression kriging, split by rho."""
    sys.path.insert(0, str(Path(__file__).resolve().parent / "experiments"))
    from diag22 import rk_predict
    m3 = PFN23(); m3.load_state_dict(torch.load(a.ckpt, map_location="cpu")["model"]); m3.eval()
    m1 = pfn20.PFN(); m1.load_state_dict(torch.load(a.b1, map_location="cpu")["model"]); m1.eval()
    rng = np.random.default_rng([SEED, 999]); res = {}
    for n in [5, 15, 40, 300]:
        rows = []
        for _ in range(a.n_tasks):
            w, net, wf, q, qf, y, rho = pfn21.sample_task(rng, n); t = lambda x: torch.tensor(x)[None]
            with torch.no_grad():
                p3 = torch.sigmoid(m3(t(w), t(net), t(wf), t(q), t(qf)))[0].numpy(); p1 = torch.sigmoid(m1(t(w), t(net), t(q)))[0].numpy()
            wd, qd, ind = w.astype(float), q.astype(float), (net >= 1).astype(float)
            pk = pfn20.ik_predict(wd, ind, qd); pr = rk_predict(wd, ind, wf.astype(float), qd, qf.astype(float))
            rows.append((float(rho), *[((p - y) ** 2).mean() for p in (p3, p1, pk, pr)]))
        r = np.array(rows); out = {}
        for lab, sel in [("all", r[:, 0] >= 0), ("rho=0", r[:, 0] == 0), ("0<rho<0.3", (r[:, 0] > 0) & (r[:, 0] < 0.3)), ("rho>=0.3", r[:, 0] >= 0.3)]:
            out[lab] = {"n": int(sel.sum()), **{k: float(r[sel, i + 1].mean()) for i, k in enumerate(["B23", "B1", "ik", "rk"])}}
        res[n] = out
        print(f"{n:3d} wells: " + "  ".join(f"{k} (n={v['n']}): B23 {v['B23']:.4f} B1 {v['B1']:.4f} ik {v['ik']:.4f} rk {v['rk']:.4f}" for k, v in out.items()), flush=True)
    hi = {n: res[n]["rho>=0.3"] for n in res}
    ok = all(hi[n]["B1"] - hi[n]["B23"] >= 0.01 for n in (40, 300)) and hi[300]["B23"] < hi[300]["rk"]
    print("LEARNING CHECK", "PASS" if ok else "FAIL", flush=True)
    json.dump({"results": res, "learning_check_pass": bool(ok)}, open(Path(a.ckpt).parent / "check.json", "w"), indent=1)


def evaluate(a):
    model = PFN23(); model.load_state_dict(torch.load(a.ckpt, map_location="cpu")["model"]); model.eval()
    inp = json.load(open(a.inputs)); M, H = inp["M"], inp["H"]; exp = {}
    for key, r in inp["wells"].items():
        fo = key.split("_f")[1]; c = inp["folds"][fo]; t = lambda x: torch.tensor(np.asarray(x), dtype=torch.float32)[None]
        w = t(np.column_stack([r["il"], r["xl"]]) / M); net = t(np.array(r["cnt"]) / H); q = t(np.column_stack([c["c_il"], c["c_xl"]]) / M)
        with torch.no_grad():
            p = torch.sigmoid(model(w, net, t(inp["feat_wells"][key]), q, t(inp["feat_cands"][fo])))[0].numpy()
        exp[f"{a.name}_{key}"] = {"n": len(c["c_il"]), "il0": c["c_il"][0], "xl0": c["c_xl"][0], "p": [round(float(x), 4) for x in p]}
    json.dump(exp, open(a.out, "w"), separators=(",", ":")); print("wrote", len(exp), "runs to", a.out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["bank", "train", "check", "eval"])
    ap.add_argument("--out"); ap.add_argument("--bank"); ap.add_argument("--maps", type=int, default=60000); ap.add_argument("--procs", type=int, default=4)
    ap.add_argument("--steps", type=int, default=0); ap.add_argument("--device", default="cpu"); ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--ckpt"); ap.add_argument("--b1"); ap.add_argument("--n-tasks", type=int, default=100); ap.add_argument("--inputs"); ap.add_argument("--name", default="pfn23")
    a = ap.parse_args(); {"bank": make_bank, "train": train, "check": check, "eval": evaluate}[a.cmd](a)
