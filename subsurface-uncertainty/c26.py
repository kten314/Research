#!/usr/bin/env python3
"""Milestone C (REGISTRY #26): conditional diffusion over 64 x 64 thickness maps, conditioned on the B network's success
map, the wells and the label-free seismic features; trained only on prior v6.

  python c26.py bank   --out cbank --maps 40000 [--procs 4]        # prior v6 maps at 64 x 64: T, features, extent
  python c26.py encode --bank cbank --enc ENC.pt [--draws 2]         # frozen B network -> P maps for random well draws
  python c26.py train  --bank cbank --out runC [--device cuda]
  python c26.py synth  --ckpt runC/c.pt --enc ENC.pt                 # synthetic gate: block-volume CRPS / coverage vs kriging
"""
import argparse, json, math, sys, time
from pathlib import Path
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F
sys.path.insert(0, str(Path(__file__).resolve().parent))
import prior4, prior5, prior6, pfn20, pfn23  # noqa: E402
prior6.install()

N, K, SEED, STEPS, BATCH, LR = 64, prior5.K, 26, 40000, 32, 2e-4
TSTEPS = 1000


def to_x(T):   # thickness (units of H) -> model space [-1, 1]
    return np.clip(np.log1p(T), 0, 2) - 1


def from_x(x):
    return np.expm1(np.clip(x, -1, 1) + 1)


# ------------------------------------------------------------------ bank (full coarse maps)
def bank_map(m):
    rng = np.random.default_rng([SEED, 7, m]); G = prior4.G; f = G // N
    T, S = prior4.sample_map(rng)
    a = rng.uniform(0.5, 1.0); ext = np.array([1.0, a]) if rng.random() < 0.5 else np.array([a, 1.0])
    Fm, rho = prior5.sample_features(rng, T, ext)
    pool = lambda X: X.reshape(*X.shape[:-2], N, f, N, f).mean((-1, -3))
    return pool(T).astype(np.float16), pool(Fm).astype(np.float16), ext.astype(np.float32), np.float32(rho)


def _bank_chunk(args):
    out, lo, hi = args
    t = np.lib.format.open_memmap(f"{out}/t.npy", "r+"); fe = np.lib.format.open_memmap(f"{out}/f.npy", "r+"); me = np.lib.format.open_memmap(f"{out}/meta.npy", "r+")
    for m in range(lo, hi):
        a, b, e, r = bank_map(m); t[m], fe[m], me[m] = a, b, (e[0], e[1], r)
    t.flush(); fe.flush(); me.flush(); return hi - lo


def make_bank(a):
    import multiprocessing as mp
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True); M = a.maps; t0 = time.time()
    for nm, sh, dt in [("t", (M, N, N), np.float16), ("f", (M, K, N, N), np.float16), ("meta", (M, 3), np.float32)]:
        np.lib.format.open_memmap(out / f"{nm}.npy", "w+", dt, sh)
    jobs = [(str(out), lo, min(lo + 500, M)) for lo in range(0, M, 500)]
    with mp.Pool(a.procs) as pool:
        done = 0
        for k in pool.imap_unordered(_bank_chunk, jobs):
            done += k; print(f"cbank {done}/{M} ({time.time() - t0:.0f} s)", flush=True)
    json.dump({"maps": M, "seconds": round(time.time() - t0)}, open(out / "bank.json", "w"))


# ------------------------------------------------------------------ wells and encoder conditioning
CELL = (np.arange(N) + 0.5) / N


def draw_wells(rng, T, ext):
    """n wells (log-uniform 1-500) at cells inside the survey rectangle; uniform or clustered toward thick target."""
    n = int(np.exp(rng.uniform(0, np.log(500))))
    ni, nx = max(1, int(round(ext[0] * N))), max(1, int(round(ext[1] * N)))
    cells = np.array([(i, j) for i in range(ni) for j in range(nx)])
    n = min(n, len(cells))
    if rng.random() < 0.5:
        pick = rng.choice(len(cells), n, replace=False)
    else:
        w = T[cells[:, 0], cells[:, 1]].astype(float) + 0.2
        cen = cells[rng.choice(len(cells), rng.integers(1, 6), p=w / w.sum())]; sd = np.exp(rng.uniform(np.log(0.02), np.log(0.2))) * N
        d2 = ((cells[:, None] - cen[None]) ** 2).sum(-1).min(1); p = np.exp(-d2 / (2 * sd * sd)) + 1e-12
        pick = rng.choice(len(cells), n, replace=False, p=p / p.sum())
    return cells[pick]


@torch.no_grad()
def encoder_pmap(enc, wells_xy, wells_net, wells_f, q_xy, q_f, dev, chunk=1024):
    """frozen B network (PFN23 class) -> P(success) at the query points, in chunks of queries."""
    out = []
    for s in range(0, q_xy.shape[1], chunk):
        out.append(torch.sigmoid(enc(wells_xy, wells_net, wells_f, q_xy[:, s:s + chunk], q_f[:, s:s + chunk])))
    return torch.cat(out, 1)


def encode(a):
    """for each bank map and draw: wells (cells), and the frozen encoder's P map over all 64 x 64 cell centres."""
    dev = a.device; enc = pfn23.PFN23(); enc.load_state_dict(torch.load(a.enc, map_location="cpu")["model"]); enc.eval().to(dev)
    t = np.load(f"{a.bank}/t.npy", mmap_mode="r"); f = np.load(f"{a.bank}/f.npy", mmap_mode="r"); meta = np.load(f"{a.bank}/meta.npy"); M = t.shape[0]
    D = a.draws; P = np.lib.format.open_memmap(f"{a.bank}/p.npy", "w+", np.float16, (M, D, N, N))
    W = np.lib.format.open_memmap(f"{a.bank}/wmask.npy", "w+", np.uint8, (M, D, N, N))
    gi, gj = np.meshgrid(CELL, CELL, indexing="ij"); q = torch.tensor(np.column_stack([gi.ravel(), gj.ravel()]), dtype=torch.float32, device=dev)[None]
    rng = np.random.default_rng([SEED, 11]); t0 = time.time()
    for m in range(M):
        T = np.asarray(t[m], np.float32); Fm = np.asarray(f[m], np.float32)
        qf = torch.tensor(Fm.reshape(K, -1).T, device=dev)[None]
        for d in range(D):
            c = draw_wells(rng, T, meta[m, :2]); wm = np.zeros((N, N), np.uint8); wm[c[:, 0], c[:, 1]] = 1; W[m, d] = wm
            wxy = torch.tensor(CELL[c], dtype=torch.float32, device=dev)[None]; wn = torch.tensor(T[c[:, 0], c[:, 1]], device=dev)[None]
            wf = torch.tensor(Fm[:, c[:, 0], c[:, 1]].T, device=dev)[None]
            P[m, d] = encoder_pmap(enc, wxy, wn, wf, q, qf, dev)[0].reshape(N, N).cpu().numpy()
        if m % 2000 == 0:
            print(f"encode {m}/{M} ({time.time() - t0:.0f} s)", flush=True)
    P.flush(); W.flush(); print("encoded", M, "maps x", D, "draws", flush=True)


# ------------------------------------------------------------------ conditional UNet
def tembed(t, dim):
    h = dim // 2; fr = torch.exp(-math.log(10000) * torch.arange(h, device=t.device) / h)
    a = t.float()[:, None] * fr[None]; return torch.cat([a.sin(), a.cos()], 1)


class Res(nn.Module):
    def __init__(self, ci, co, td):
        super().__init__()
        self.n1 = nn.GroupNorm(8, ci); self.c1 = nn.Conv2d(ci, co, 3, padding=1); self.t = nn.Linear(td, co)
        self.n2 = nn.GroupNorm(8, co); self.c2 = nn.Conv2d(co, co, 3, padding=1); self.s = nn.Conv2d(ci, co, 1) if ci != co else nn.Identity()

    def forward(self, x, te):
        h = self.c1(F.silu(self.n1(x))) + self.t(te)[:, :, None, None]
        return self.c2(F.silu(self.n2(h))) + self.s(x)


class UNet(nn.Module):
    """input: noisy x (1) + conditioning (P, well value, well mask, K features, survey mask) = 1 + 4 + K channels."""
    def __init__(self, ch=(64, 128, 256), td=256):
        super().__init__()
        cin = 1 + 4 + K; self.td = td
        self.temb = nn.Sequential(nn.Linear(td, td), nn.SiLU(), nn.Linear(td, td))
        self.inp = nn.Conv2d(cin, ch[0], 3, padding=1)
        self.down = nn.ModuleList(); self.up = nn.ModuleList(); c = ch[0]; skips = []
        for i, co in enumerate(ch):
            self.down.append(nn.ModuleList([Res(c, co, td), Res(co, co, td), nn.Conv2d(co, co, 3, stride=2, padding=1) if i < len(ch) - 1 else nn.Identity()]))
            skips.append(co); c = co
        self.mid = nn.ModuleList([Res(c, c, td), Res(c, c, td)])
        for i, co in reversed(list(enumerate(ch))):
            self.up.append(nn.ModuleList([Res(c + skips[i], co, td), Res(co, co, td), nn.Upsample(scale_factor=2) if i > 0 else nn.Identity()]))
            c = co
        self.out = nn.Sequential(nn.GroupNorm(8, c), nn.SiLU(), nn.Conv2d(c, 1, 3, padding=1))

    def forward(self, x, cond, t):
        te = self.temb(tembed(t, self.td)); h = self.inp(torch.cat([x, cond], 1)); hs = []
        for r1, r2, dn in self.down:
            h = r2(r1(h, te), te); hs.append(h); h = dn(h)
        for r in self.mid:
            h = r(h, te)
        for r1, r2, upm in self.up:
            h = r2(r1(torch.cat([h, hs.pop()], 1), te), te); h = upm(h)
        return self.out(h)


def schedule(dev):
    s = 0.008; tt = torch.linspace(0, TSTEPS, TSTEPS + 1, device=dev) / TSTEPS
    ab = torch.cos((tt + s) / (1 + s) * math.pi / 2) ** 2; ab = ab / ab[0]
    return ab[1:].clamp(1e-5, 1.0)                                          # alpha-bar for t = 1..T


def cond_tensor(P, wmask, T, Fm, ext):
    """(4 + K, N, N): P, well value (model space, 0 off-well), well mask, survey mask, features."""
    sm = np.zeros((N, N), np.float32); sm[:max(1, int(round(ext[0] * N))), :max(1, int(round(ext[1] * N)))] = 1
    wv = np.where(wmask > 0, to_x(T), 0).astype(np.float32)
    return np.concatenate([P[None], wv[None], wmask[None].astype(np.float32), sm[None], Fm], 0).astype(np.float32)


class CTasks(torch.utils.data.IterableDataset):
    def __init__(self, bank):
        self.bank = bank

    def __iter__(self):
        info = torch.utils.data.get_worker_info(); wid = info.id if info else 0; rng = np.random.default_rng([SEED, 13, wid])
        t = np.load(f"{self.bank}/t.npy", mmap_mode="r"); f = np.load(f"{self.bank}/f.npy", mmap_mode="r"); p = np.load(f"{self.bank}/p.npy", mmap_mode="r")
        w = np.load(f"{self.bank}/wmask.npy", mmap_mode="r"); meta = np.load(f"{self.bank}/meta.npy"); M, D = p.shape[:2]
        while True:
            xs, cs = [], []
            for _ in range(BATCH):
                m, d = rng.integers(M), rng.integers(D); T = np.asarray(t[m], np.float32)
                c = cond_tensor(np.asarray(p[m, d], np.float32), np.asarray(w[m, d]), T, np.asarray(f[m], np.float32), meta[m, :2])
                if rng.random() < 0.5:                                      # random flip: geology has no preferred orientation
                    T, c = T[::-1].copy(), c[:, ::-1].copy()
                xs.append(to_x(T)[None]); cs.append(c)
            yield torch.tensor(np.stack(xs)), torch.tensor(np.stack(cs))


def train(a):
    torch.manual_seed(SEED); dev = a.device; model = UNet().to(dev); ab = schedule(dev); steps = a.steps or STEPS
    opt = torch.optim.AdamW(model.parameters(), lr=LR, weight_decay=0.0)
    sched = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: min(1, (s + 1) / 1000) * 0.5 * (1 + math.cos(math.pi * min(s, steps) / steps)))
    ema = UNet().to(dev); ema.load_state_dict(model.state_dict()); [q.requires_grad_(False) for q in ema.parameters()]
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True); log = open(out / "train_log.txt", "a"); start = 0; t0 = time.time(); hist = []
    if (out / "c.pt").exists():
        ck = torch.load(out / "c.pt", map_location=dev); model.load_state_dict(ck["model"]); ema.load_state_dict(ck["ema"])
        opt.load_state_dict(ck["opt"]); sched.load_state_dict(ck["sched"]); start = ck["step"]; log.write(f"resumed at step {start}\n"); print("resumed at", start, flush=True)
        if start >= steps: return
    dl = torch.utils.data.DataLoader(CTasks(a.bank), batch_size=None, num_workers=a.workers, persistent_workers=a.workers > 0)
    for step, (x0, c) in enumerate(dl, start + 1):
        x0, c = x0.to(dev), c.to(dev); sm = c[:, 3:4]
        tt = torch.randint(0, TSTEPS, (x0.shape[0],), device=dev); e = torch.randn_like(x0); abt = ab[tt][:, None, None, None]
        xt = abt.sqrt() * x0 + (1 - abt).sqrt() * e
        loss = (((model(xt, c, tt) - e) ** 2) * sm).sum() / sm.sum()
        opt.zero_grad(); loss.backward(); torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0); opt.step(); sched.step(); hist.append(loss.item())
        with torch.no_grad():
            for pe, pm in zip(ema.parameters(), model.parameters()):
                pe.mul_(0.999).add_(pm, alpha=0.001)
        if step % 250 == 0:
            msg = f"step {step}: loss {np.mean(hist[-250:]):.4f} ({time.time() - t0:.0f} s)"; print(msg, flush=True); log.write(msg + "\n"); log.flush()
        if step % 2500 == 0 or step == steps:
            torch.save({"model": model.state_dict(), "ema": ema.state_dict(), "opt": opt.state_dict(), "sched": sched.state_dict(), "step": step}, out / "c.pt.tmp")
            (out / "c.pt.tmp").replace(out / "c.pt")
        if step >= steps:
            break


@torch.no_grad()
def sample(model, cond, n_real, dev, steps=50, gen=None, tau=1.0):
    """DDIM (eta = 0 between steps, fresh noise per realization) with x0-replacement at well cells; cond (C, N, N) -> (n_real, N, N) thickness.
    tau scales the starting noise (#28; tau = 1 is the #26 sampler, unchanged)."""
    ab = schedule(dev); c = torch.tensor(cond, device=dev)[None].repeat(n_real, 1, 1, 1)
    wm, wv = c[:, 2:3], c[:, 1:2]; ts = torch.linspace(TSTEPS - 1, 0, steps, device=dev).long()
    x = tau * torch.randn((n_real, 1, N, N), device=dev, generator=gen)
    for i, t in enumerate(ts):
        abt = ab[t]; eps = model(x, c, t.repeat(n_real))
        x0 = ((x - (1 - abt).sqrt() * eps) / abt.sqrt()).clamp(-1, 1); x0 = torch.where(wm > 0, wv, x0)
        if i + 1 < len(ts):
            abn = ab[ts[i + 1]]; x = abn.sqrt() * x0 + (1 - abn).sqrt() * eps
        else:
            x = x0
    return from_x(x[:, 0].cpu().numpy())


# ------------------------------------------------------------------ synthetic gate
def block_volumes(T, ext, nb=4):
    """connected-volume proxy per block: sum of T over cells with T >= 1, in nb x nb blocks of the survey rectangle."""
    ni, nx = max(nb, int(round(ext[0] * N))), max(nb, int(round(ext[1] * N))); bi, bx = ni // nb, nx // nb
    V = np.where(T >= 1, T, 0)
    return np.array([V[..., i * bi:(i + 1) * bi, j * bx:(j + 1) * bx].sum((-1, -2)) for i in range(nb) for j in range(nb)]).T if V.ndim == 3 else \
        np.array([V[i * bi:(i + 1) * bi, j * bx:(j + 1) * bx].sum() for i in range(nb) for j in range(nb)])


def crps(samples, y):
    s = np.asarray(samples, float); return float(np.abs(s - y).mean() - 0.5 * np.abs(s[:, None] - s[None]).mean())


def _ok_weights(w, v, q, ranges=(0.01, 0.03, 0.1, 0.3, 1.0), nugget=0.05):
    """ordinary-kriging weights (exponential covariance, range by leave-one-out on v, as diag22._ok) -> (lam (q x n), range)."""
    def cov(d, r): return (1 - nugget) * np.exp(-d / r) + nugget * (d == 0)
    n = len(w); dww = np.sqrt(((w[:, None] - w[None]) ** 2).sum(-1)); best, br = 1e18, ranges[0]
    for r in ranges:
        A = np.block([[cov(dww, r), np.ones((n, 1))], [np.ones((1, n)), np.zeros((1, 1))]]); Ai = np.linalg.pinv(A)
        e = float(((Ai[:n, :n] @ v / np.diag(Ai)[:n]) ** 2).mean())
        if e < best: best, br = e, r
    A = np.block([[cov(dww, br), np.ones((n, 1))], [np.ones((1, n)), np.zeros((1, 1))]])
    dqw = np.sqrt(((q[:, None] - w[None]) ** 2).sum(-1)); b = np.column_stack([cov(dqw, br), np.ones(len(q))])
    return np.linalg.solve(A + 1e-9 * np.eye(n + 1), b.T).T[:, :n], br


def _exp_field(rng, r, n_real):
    """unconditional stationary Gaussian fields on the 64 grid, exponential covariance of range r (FFT on a 2x padded torus), unit variance."""
    M = 2 * N; k = np.minimum(np.arange(M), M - np.arange(M)) / N
    C = np.exp(-np.sqrt(k[:, None] ** 2 + k[None] ** 2) / r); S = np.sqrt(np.clip(np.fft.fft2(C).real, 0, None))
    z = np.fft.ifft2(S * np.fft.fft2(rng.standard_normal((n_real, M, M)))).real[:, :N, :N]
    return z / (z.std((1, 2), keepdims=True) + 1e-9)


def kriging_reals(rng, wc, wT, ext, n_real):
    """benchmark analogue on the 64 grid: Gaussian conditional simulation of thickness (conditioning by kriging):
    unconditional field with the LOO-chosen exponential range and the wells' variance, plus ordinary kriging of the
    well residuals; clipped at 0. With < 3 wells: the wells' mean (or 0.5 H) plus an unconditioned field of range 0.1."""
    gi, gj = np.meshgrid(CELL, CELL, indexing="ij"); q = np.column_stack([gi.ravel(), gj.ravel()]); w = CELL[wc]; v = wT.astype(float)
    if len(w) < 3 or v.std() < 1e-6:
        m = v.mean() if len(v) else 0.5; sd = max(v.std(), 0.3) if len(v) > 1 else 0.5
        return np.clip(m + sd * _exp_field(rng, 0.1, n_real), 0, None)
    lam, r = _ok_weights(w, v, q); zu = v.std() * _exp_field(rng, r, n_real) + v.mean()
    res = v[None] - zu[:, wc[:, 0], wc[:, 1]]
    return np.clip(zu + (res @ lam.T).reshape(n_real, N, N), 0, None)


def synth(a):
    dev = a.device; ck = torch.load(a.ckpt, map_location="cpu"); model = UNet(); model.load_state_dict(ck["ema"]); model.eval().to(dev)
    enc = pfn23.PFN23(); enc.load_state_dict(torch.load(a.enc, map_location="cpu")["model"]); enc.eval().to(dev)
    rng = np.random.default_rng([SEED, 999]); res = {}; R = a.n_real
    gi, gj = np.meshgrid(CELL, CELL, indexing="ij"); q = torch.tensor(np.column_stack([gi.ravel(), gj.ravel()]), dtype=torch.float32, device=dev)[None]
    for n in (5, 15, 40, 300):
        rows = []
        for k in range(a.n_tasks):
            T, Fm, ext, _ = bank_map(10 ** 7 + 1000 * n + k); T = T.astype(np.float32); Fm = Fm.astype(np.float32)
            ni, nx = max(1, int(round(ext[0] * N))), max(1, int(round(ext[1] * N))); cells = np.array([(i, j) for i in range(ni) for j in range(nx)])
            wc = cells[rng.choice(len(cells), min(n, len(cells)), replace=False)]; wm = np.zeros((N, N), np.uint8); wm[wc[:, 0], wc[:, 1]] = 1
            wxy = torch.tensor(CELL[wc], dtype=torch.float32, device=dev)[None]
            P = encoder_pmap(enc, wxy, torch.tensor(T[wc[:, 0], wc[:, 1]], device=dev)[None], torch.tensor(Fm[:, wc[:, 0], wc[:, 1]].T, device=dev)[None],
                             q, torch.tensor(Fm.reshape(K, -1).T, device=dev)[None], dev)[0].reshape(N, N).cpu().numpy()
            Rc = sample(model, cond_tensor(P, wm, T, Fm, ext), R, dev); Rk = kriging_reals(rng, wc, T[wc[:, 0], wc[:, 1]], ext, R)
            m = np.zeros((N, N), bool); m[:ni, :nx] = True; y = (T >= 1)[m]
            vt = block_volumes(T, ext); vc = block_volumes(Rc, ext); vk = block_volumes(Rk, ext)
            row = {"crps_c": np.mean([crps(vc[:, b], vt[b]) for b in range(len(vt))]), "crps_k": np.mean([crps(vk[:, b], vt[b]) for b in range(len(vt))]),
                   "cov_c": np.mean([(np.quantile(vc[:, b], .1) <= vt[b] <= np.quantile(vc[:, b], .9)) for b in range(len(vt))]),
                   "cov_k": np.mean([(np.quantile(vk[:, b], .1) <= vt[b] <= np.quantile(vk[:, b], .9)) for b in range(len(vt))]),
                   "brier_c": float((((Rc >= 1).mean(0)[m] - y) ** 2).mean()), "brier_b": float(((P[m] - y) ** 2).mean()),
                   "brier_k": float((((Rk >= 1).mean(0)[m] - y) ** 2).mean()),
                   "well_err": float(np.abs(Rc[:, wm > 0] - np.minimum(T[wm > 0], from_x(1.0))).max())}
            rows.append(row)
        res[n] = {k: float(np.mean([r[k] for r in rows])) for k in rows[0]}
        print(n, "wells:", "  ".join(f"{k} {v:.4f}" for k, v in res[n].items()), flush=True)
    ok = all(0.75 <= res[n]["cov_c"] <= 0.85 and res[n]["crps_c"] < res[n]["crps_k"] and res[n]["brier_c"] <= res[n]["brier_b"] + 0.005 for n in (40, 300)) \
        and max(res[n]["well_err"] for n in res) < 0.05
    print("SYNTHETIC GATE", "PASS" if ok else "FAIL", flush=True)
    json.dump({"results": res, "pass": bool(ok)}, open(Path(a.ckpt).parent / "synth_gate.json", "w"), indent=1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["bank", "encode", "train", "synth"])
    ap.add_argument("--out"); ap.add_argument("--bank"); ap.add_argument("--maps", type=int, default=40000); ap.add_argument("--procs", type=int, default=4)
    ap.add_argument("--enc"); ap.add_argument("--draws", type=int, default=2); ap.add_argument("--steps", type=int, default=0)
    ap.add_argument("--device", default="cpu"); ap.add_argument("--workers", type=int, default=2); ap.add_argument("--ckpt")
    ap.add_argument("--n-tasks", type=int, default=50); ap.add_argument("--n-real", type=int, default=16)
    a = ap.parse_args(); {"bank": make_bank, "encode": encode, "train": train, "synth": synth}[a.cmd](a)
