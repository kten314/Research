# Phase 1 - xsurv (REGISTRY #17): 3D U-Net trained ONLY on synthetic surveys (generator v2), tested zero-shot on
# Parihaka and F3 with wells only. Source: phase1/notebooks/xsurv.py (+ synthetic_lab2.py inlined below as GEN_SRC).
# Run once with PHASE = "train" (generate, train, calibrate on held-out synthetic surveys, report), then with
# PHASE = "eval" (predict, simulate and score the real surveys). Models and calibration are saved in between.
# ---------------------------------------------------------------- settings
import os
PHASE = globals().get("PHASE_OVERRIDE", os.environ.get("XSURV_PHASE", "train"))   # "train" or "eval"
N_TRAIN, N_VAL, N_WELLSETS = 200, 24, 4      # synthetic surveys for training / calibration; well sets per survey
SYN_SHAPE, SYN_SEED = (192, 192, 256), 2017
SYN_BLOCKS, SYN_BUFFER = 2, 16                 # well maps per block from wells outside it and its buffer (as on real data)
WELL_RANGE = (3, 60)                           # wells per synthetic well set, log-uniform
N_MEMBERS, STEPS, BATCH, PATCH, INFER_PATCH, BASE_CH, LR = 3, 4000, 4, 64, 128, 16, 2e-3
VAL_EVERY, N_VAL_PATCH = 500, 48
R_PER_MEMBER, PFIELD_SIGMA = 8, 8.0
COND_RANGE, COND_NUGGET = 3200.0, 0.05
H_SYN, A_SYN, SPC_SYN = 20, 25, 10             # success rule on synthetic calibration surveys (as the real H, A)
DATASETS, FOLDS, TAGS = ["parihaka", "f3"], [0, 1, 2, 3], ["n5", "n15", "n40", "n300"]
TTA, SEED = True, 20261126
SMOKE = os.environ.get("PHASE1_SMOKE") == "1"
if SMOKE:
    N_TRAIN, N_VAL, N_WELLSETS, SYN_SHAPE, SYN_BUFFER = 4, 2, 2, (64, 64, 64), 4
    N_MEMBERS, STEPS, BATCH, PATCH, INFER_PATCH, BASE_CH = 1, 4, 2, 32, 64, 4
    VAL_EVERY, N_VAL_PATCH, R_PER_MEMBER = 2, 2, 2
    DATASETS, FOLDS, TAGS = ["f3"], [0], ["n15"]

# ---------------------------------------------------------------- inputs and code
import json, shutil, subprocess, sys, time, zipfile, hashlib  # noqa: E401
from pathlib import Path
import numpy as np
from scipy import ndimage
INPUT = Path(os.environ.get("PHASE1_INPUT", "/kaggle/input"))
WORK = Path(os.environ.get("PHASE1_WORK", "/kaggle/working"))
OUT = WORK / "xsurv_out"; (OUT / "models").mkdir(parents=True, exist_ok=True)
if "_ih" in globals() and "PHASE_OVERRIDE" not in globals():   # keep this cell's source so PHASE "eval" can re-run it
    (WORK / "xsurv_src.py").write_text(_ih[-1])

def find(pattern, required=True):
    hits = sorted(p for p in INPUT.rglob(pattern) if "__MACOSX" not in p.parts)
    if not hits and required:
        raise FileNotFoundError(f"No file matching {pattern} under {INPUT}. Did you add the dataset?")
    return hits

code_hits = [p.parent for p in find("scoring.py", required=False)]
if not code_hits:
    zipfile.ZipFile(find("phase1_kaggle.zip")[0]).extractall(WORK / "bundle")
    code_hits = [p.parent for p in (WORK / "bundle").rglob("scoring.py")]
CODE = code_hits[0]; sys.path.insert(0, str(CODE))
GEN_DIR = WORK / "gen"; GEN_DIR.mkdir(exist_ok=True)
(GEN_DIR / "synthetic_lab2.py").write_text(GEN_SRC); sys.path.insert(0, str(GEN_DIR))
print("generator sha", hashlib.sha256(GEN_SRC.encode()).hexdigest()[:12], "| code:", CODE)
import tomllib
import synthetic_lab2 as G
from parihaka_audit import load_array, to_il_xl_z
from wells import fold_masks
from scoring import reservoir_lut, success_counts
from baseline_ik import correlated_uniform, ok_weights, ok_variance

def maps_from_wells(il, xl, ind, shape2, blocks, buf, L):
    """Kriged thickness mean/std and target-centre mean/std (4, per trace) for every block from the wells outside the
    block and its buffer. ind: (n_wells, nz) bool target columns. Same definition on synthetic and real surveys."""
    t = ind.sum(1).astype(float); has = t > 0
    zc = np.array([np.nonzero(r)[0].mean() if r.any() else np.nan for r in ind])
    xy = np.column_stack([il, xl]).astype(float)
    M = np.zeros(shape2 + (4,), np.float32)
    for b in blocks:
        near = (il >= b["il0"] - buf) & (il < b["il1"] + buf) & (xl >= b["xl0"] - buf) & (xl < b["xl1"] + buf)
        ii, xx = np.meshgrid(np.arange(b["il0"], b["il1"]), np.arange(b["xl0"], b["xl1"]), indexing="ij")
        tg = np.column_stack([ii.ravel(), xx.ravel()]).astype(float)
        s1, s2 = ~near, ~near & has
        if s1.sum() >= 1:
            tm = np.clip(ok_weights(xy[s1], tg, COND_RANGE, COND_NUGGET) @ t[s1], 0, None)
            ts = np.sqrt(ok_variance(xy[s1], tg, COND_RANGE, COND_NUGGET, float(t[s1].var())))
        else:
            tm, ts = np.zeros(len(tg)), np.zeros(len(tg))
        if s2.sum() >= 2:
            zm = ok_weights(xy[s2], tg, COND_RANGE, COND_NUGGET) @ zc[s2]
            zs = np.sqrt(ok_variance(xy[s2], tg, COND_RANGE, COND_NUGGET, float(zc[s2].var())))
        else:
            zm, zs = np.full(len(tg), L / 2), np.full(len(tg), L / 4)
        M[b["il0"]:b["il1"], b["xl0"]:b["xl1"]] = np.stack([tm, ts, zm, zs], -1).reshape(ii.shape + (4,))
    return M

def grid_blocks(n_il, n_xl, k):
    e_i, e_x = np.linspace(0, n_il, k + 1).astype(int), np.linspace(0, n_xl, k + 1).astype(int)
    return [{"il0": e_i[a], "il1": e_i[a + 1], "xl0": e_x[b], "xl1": e_x[b + 1]} for a in range(k) for b in range(k)]

def make_survey(idx):
    rng = np.random.default_rng([SYN_SEED, idx]); p = G.sample_params(rng)
    seis, lab, _, _, _ = G.build(rng, *SYN_SHAPE, p)
    t = lab.astype(bool); n_il, n_xl, nz = t.shape
    wr = np.random.default_rng([SYN_SEED, idx, 77]); blocks = grid_blocks(n_il, n_xl, SYN_BLOCKS); maps, counts = [], []
    for _ in range(N_WELLSETS):
        n = int(round(np.exp(wr.uniform(np.log(WELL_RANGE[0]), np.log(WELL_RANGE[1])))))
        k = wr.choice(n_il * n_xl, n, replace=False); il, xl = k // n_xl, k % n_xl   # distinct traces, as real wells
        maps.append(maps_from_wells(il, xl, t[il, xl], (n_il, n_xl), blocks, SYN_BUFFER, nz)); counts.append(n)
    s = np.clip(seis / (seis.std() + 1e-9), -5, 5).astype(np.float16)
    return s, t, np.stack(maps).astype(np.float16), counts

# ---------------------------------------------------------------- model
import torch, torch.nn as nn, torch.nn.functional as F
DEV = "cuda" if torch.cuda.is_available() else "cpu"; AMP = DEV == "cuda"
print("device:", DEV, torch.cuda.get_device_name(0) if AMP else "", "| phase:", PHASE)

def block(cin, cout):
    return nn.Sequential(nn.Conv3d(cin, cout, 3, padding=1, bias=False), nn.GroupNorm(min(8, cout // 2), cout), nn.ReLU(inplace=True),
                         nn.Conv3d(cout, cout, 3, padding=1, bias=False), nn.GroupNorm(min(8, cout // 2), cout), nn.ReLU(inplace=True))

class UNet3D(nn.Module):
    def __init__(self, cin=5, k=1, b=16):
        super().__init__()
        c = [b, 2 * b, 4 * b, 8 * b]
        self.e = nn.ModuleList([block(cin, c[0]), block(c[0], c[1]), block(c[1], c[2]), block(c[2], c[3])])
        self.up = nn.ModuleList([nn.ConvTranspose3d(c[i + 1], c[i], 2, stride=2) for i in range(3)])
        self.d = nn.ModuleList([block(2 * c[i], c[i]) for i in range(3)])
        self.head = nn.Conv3d(c[0], k, 1)
    def forward(self, x):
        skips = []
        for i, enc in enumerate(self.e):
            x = enc(x)
            if i < 3:
                skips.append(x); x = F.max_pool3d(x, 2)
        for i in reversed(range(3)):
            x = self.d[i](torch.cat([self.up[i](x), skips[i]], 1))
        return self.head(x)[:, 0]

def to_input(sp, cp):  # (B, il, xl, L) seismic, (B, il, xl, 4) maps -> (B, 5, il, xl, L); no absolute-depth channel
    b = torch.from_numpy(np.ascontiguousarray(sp, dtype=np.float32))
    c = torch.from_numpy(np.ascontiguousarray(cp, dtype=np.float32))
    z = torch.arange(b.shape[-1], dtype=torch.float32).view(1, 1, 1, -1)
    ch = [b, (c[..., 0:1] / 40).expand_as(b), (c[..., 1:2] / 40).expand_as(b),
          ((z - c[..., 2:3]) / 20).clamp(-5, 5).expand_as(b), (c[..., 3:4] / 20).expand_as(b)]
    return torch.stack(ch, 1).to(DEV)

def pad_L(a, L):
    if a.shape[-1] == L: return a
    out = np.zeros(a.shape[:-1] + (L,), a.dtype); out[..., :a.shape[-1]] = a; return out

def predict(net, seis, maps, nz):
    """P(target) over a whole survey (il, xl, nz), blended overlapping patches, 4 lateral flips."""
    net.eval(); P = INFER_PATCH; st = max(8, P * 3 // 4); n_il, n_xl, L = seis.shape
    acc = np.zeros((n_il, n_xl, L), np.float32); wsum = np.zeros((n_il, n_xl, 1), np.float32)
    ramp = np.minimum(np.arange(P) + 1, np.arange(P)[::-1] + 1).astype(np.float32); w2 = np.minimum.outer(ramp, ramp)[..., None]
    starts = lambda n: sorted(set(list(range(0, max(n - P, 0) + 1, st)) + [max(n - P, 0)]))
    flips = [(False, False), (True, False), (False, True), (True, True)] if TTA else [(False, False)]
    with torch.no_grad(), torch.autocast(DEV, enabled=AMP):
        for i0 in starts(n_il):
            for x0 in starts(n_xl):
                sp0, cp0 = seis[i0:i0 + P, x0:x0 + P][None], maps[i0:i0 + P, x0:x0 + P][None]; pr = 0
                for fi, fx in flips:
                    sl = (slice(None), slice(None, None, -1) if fi else slice(None), slice(None, None, -1) if fx else slice(None))
                    q = torch.sigmoid(net(to_input(sp0[sl], cp0[sl])).float())[0].cpu().numpy()
                    pr = pr + q[(sl[1], sl[2])] / len(flips)
                ww = w2[:sp0.shape[1], :sp0.shape[2]]
                acc[i0:i0 + P, x0:x0 + P] += pr * ww; wsum[i0:i0 + P, x0:x0 + P] += ww
    net.train(); return (acc / wsum)[:, :, :nz]

def logit(p): return np.log(np.clip(p, 1e-6, 1 - 1e-6) / np.clip(1 - p, 1e-6, 1))

def fit_platt(p, y):
    from scipy.optimize import minimize
    x = logit(p).astype(np.float64)
    def f(w):
        z = w[0] * x + w[1]; g = 1 / (1 + np.exp(-np.clip(z, -30, 30))) - y
        return (np.mean(np.logaddexp(0, z) - y * z) + 1e-3 * ((w[0] - 1) ** 2 + w[1] ** 2),
                np.array([np.mean(g * x) + 2e-3 * (w[0] - 1), np.mean(g) + 2e-3 * w[1]]))
    r = minimize(f, [1.0, 0.0], jac=True, method="L-BFGS-B", bounds=[(0.05, 5.0), (-10.0, 10.0)])
    return float(r.x[0]), float(r.x[1])

def fit_shift(p, y, penalty=0.02):
    from scipy.optimize import minimize_scalar
    x = logit(p).astype(np.float64)
    return float(minimize_scalar(lambda b: np.mean(np.logaddexp(0, x + b) - y * (x + b)) + penalty * b * b,
                                 bounds=(-4, 4), method="bounded").x)

def apply_platt(p, a, b): return (1 / (1 + np.exp(-(a * logit(p) + b)))).astype(np.float32)

def simulate(Ps, H, A, cand, blocks, seed):
    """Realizations: each member's calibrated P thresholded by a laterally correlated, column-constant field.
    Returns P(success) at the candidates, per-block mean success counts per realization, mean reservoir."""
    rng = np.random.default_rng(seed); hits = np.zeros(len(cand[0])); vols = []; mres = np.zeros(Ps[0].shape, np.float32); n = 0
    for Pm in Ps:
        for _ in range(R_PER_MEMBER):
            r = correlated_uniform(rng, Pm.shape[:2] + (1,), PFIELD_SIGMA, 0.0) < Pm
            sc = success_counts(r, H, A); hits += sc[cand] >= H; mres += r; n += 1
            vols.append([sc[b["il0"]:b["il1"], b["xl0"]:b["xl1"]].mean() for b in blocks])
    return hits / n, np.array(vols), mres / n

# ---------------------------------------------------------------- PHASE train: synthetic only
if PHASE == "train":
    from multiprocessing import Pool
    t0 = time.time()
    with Pool(min(4, os.cpu_count() or 1)) as pool:
        surveys = pool.map(make_survey, range(N_TRAIN + N_VAL), chunksize=1)
    print(f"generated {len(surveys)} synthetic surveys in {time.time() - t0:.0f} s; target share "
          f"{np.mean([s[1].mean() for s in surveys]):.3f}; wells per set {np.percentile([c for s in surveys for c in s[3]], [5, 50, 95])}")
    tr, va = list(range(N_TRAIN)), list(range(N_TRAIN, N_TRAIN + N_VAL))
    cols = [np.argwhere(s[1].any(-1)) for s in surveys]

    def sample(rng, ids, n, P, augment=True):
        xs, ys, cs = [], [], []
        for _ in range(n):
            i = ids[rng.integers(len(ids))]; s, t, M = surveys[i][0], surveys[i][1], surveys[i][2][rng.integers(N_WELLSETS)]
            n_il, n_xl = t.shape[:2]
            if len(cols[i]) and rng.random() < 0.5: ci, cx = cols[i][rng.integers(len(cols[i]))]
            else: ci, cx = rng.integers(n_il), rng.integers(n_xl)
            i0 = int(np.clip(ci - P // 2, 0, n_il - P)); x0 = int(np.clip(cx - P // 2, 0, n_xl - P))
            sp, tp, cp = s[i0:i0 + P, x0:x0 + P].astype(np.float32), t[i0:i0 + P, x0:x0 + P], M[i0:i0 + P, x0:x0 + P].astype(np.float32)
            if augment:
                if rng.random() < 0.5: sp, tp, cp = sp[::-1], tp[::-1], cp[::-1]
                if rng.random() < 0.5: sp, tp, cp = sp[:, ::-1], tp[:, ::-1], cp[:, ::-1]
                if rng.random() < 0.5: sp, tp, cp = sp.transpose(1, 0, 2), tp.transpose(1, 0, 2), cp.transpose(1, 0, 2)
                sp = sp * rng.uniform(0.7, 1.4) * (1 if rng.random() < 0.5 else -1)   # gain and polarity vary between surveys
            xs.append(np.ascontiguousarray(sp)); ys.append(np.ascontiguousarray(tp)); cs.append(np.ascontiguousarray(cp))
        return np.stack(xs), np.stack(ys), np.stack(cs)

    vx, vy, vc = sample(np.random.default_rng([SEED, 999]), va, N_VAL_PATCH, PATCH, False)
    def val_loss(net):
        net.eval(); tot = 0.0
        with torch.no_grad(), torch.autocast(DEV, enabled=AMP):
            for k in range(0, len(vx), BATCH):
                lg = net(to_input(vx[k:k + BATCH], vc[k:k + BATCH])).float()
                tot += F.binary_cross_entropy_with_logits(lg, torch.from_numpy(vy[k:k + BATCH].astype(np.float32)).to(DEV), reduction="sum").item()
        net.train(); return tot / vy.size

    log = open(OUT / "train_log.txt", "a"); calib = []
    for m in range(N_MEMBERS):
        ck = OUT / "models" / f"xsurv_m{m}_s{STEPS}.pt"
        net = UNet3D(5, 1, BASE_CH).to(DEV)
        if ck.exists():
            net.load_state_dict(torch.load(ck, map_location=DEV)); print("loaded", ck.name)
        else:
            rng = np.random.default_rng([SEED, m]); torch.manual_seed(SEED + m)
            opt = torch.optim.AdamW(net.parameters(), lr=LR, weight_decay=1e-4)
            sched = torch.optim.lr_scheduler.OneCycleLR(opt, max_lr=LR, total_steps=STEPS, pct_start=0.1)
            scaler = torch.amp.GradScaler(enabled=AMP); best, best_state, t1 = val_loss(net), None, time.time()
            for step in range(1, STEPS + 1):
                xb, yb, cb = sample(rng, tr, BATCH, PATCH)
                with torch.autocast(DEV, enabled=AMP):
                    loss = F.binary_cross_entropy_with_logits(net(to_input(xb, cb)).float(), torch.from_numpy(yb.astype(np.float32)).to(DEV))
                opt.zero_grad(set_to_none=True); scaler.scale(loss).backward(); scaler.step(opt); scaler.update(); sched.step()
                if step % VAL_EVERY == 0 or step == STEPS:
                    vl = val_loss(net)
                    if vl < best: best, best_state = vl, {k: v.detach().cpu().clone() for k, v in net.state_dict().items()}
                    msg = f"member {m} step {step}: train {loss.item():.4f} val {vl:.4f} ({time.time() - t1:.0f} s)"; print(msg); log.write(msg + "\n"); log.flush()
            if best_state is not None: net.load_state_dict(best_state)
            torch.save(net.state_dict(), ck)
        # voxel-level Platt on the held-out synthetic surveys (their first well set)
        pv, yv = [], []
        for i in va:
            s, t, M = surveys[i][0], surveys[i][1], surveys[i][2][0]; L = int(np.ceil(t.shape[2] / 8) * 8)
            P = predict(net, pad_L(s, L), M, t.shape[2]); k = np.random.default_rng([SEED, m, i]).choice(P.size, min(P.size, 20000), replace=False)
            pv.append(P.ravel()[k]); yv.append(t.ravel()[k])
        a, b = fit_platt(np.concatenate(pv), np.concatenate(yv).astype(float)); calib.append({"member": m, "platt_a": a, "platt_b": b})
        print(f"member {m}: voxel Platt a={a:.2f} b={b:.2f}"); del net
        if AMP: torch.cuda.empty_cache()
    # candidate-level shift and a held-out synthetic report: every validation survey with every well set
    nets = []
    for m in range(N_MEMBERS):
        net = UNet3D(5, 1, BASE_CH).to(DEV); net.load_state_dict(torch.load(OUT / "models" / f"xsurv_m{m}_s{STEPS}.pt", map_location=DEV)); nets.append(net)
    pc, yc, wc = [], [], []
    for i in va:
        s, t = surveys[i][0], surveys[i][1]; n_il, n_xl, nz = t.shape; L = int(np.ceil(nz / 8) * 8)
        lat = np.zeros((n_il, n_xl), bool); lat[SPC_SYN // 2::SPC_SYN, SPC_SYN // 2::SPC_SYN] = True; cand = np.nonzero(lat)
        y = (success_counts(t, H_SYN, A_SYN)[cand] >= H_SYN).astype(float)
        for w in range(N_WELLSETS):
            Ps = [apply_platt(predict(nets[m], pad_L(s, L), surveys[i][2][w], nz), calib[m]["platt_a"], calib[m]["platt_b"]) for m in range(N_MEMBERS)]
            p, _, _ = simulate(Ps, H_SYN, A_SYN, cand, [], [SEED, i, w])
            pc.append(p); yc.append(y); wc.append(np.full(len(y), surveys[i][3][w]))
    pc, yc, wc = np.concatenate(pc), np.concatenate(yc), np.concatenate(wc)
    shift = fit_shift(np.clip(pc, 0.02, 0.98), yc); pcal = apply_platt(np.clip(pc, 0.02, 0.98), 1.0, shift)
    rep = {"n_val_candidates": int(len(yc)), "base_rate": float(yc.mean()), "candidate_shift": shift,
           "brier_before": float(((pc - yc) ** 2).mean()), "brier_after": float(((pcal - yc) ** 2).mean()),
           "brier_constant": float(((yc.mean() - yc) ** 2).mean())}
    for lo, hi in [(3, 8), (8, 20), (20, 61)]:
        k = (wc >= lo) & (wc < hi)
        if k.any(): rep[f"brier_after_wells_{lo}_{hi - 1}"] = float(((pcal[k] - yc[k]) ** 2).mean())
    (OUT / "calibration.json").write_text(json.dumps({"members": calib, "synthetic_validation": rep}, indent=2))
    print("SYNTH_VAL=" + json.dumps(rep))

# ---------------------------------------------------------------- PHASE eval: zero-shot on the real surveys
F3_FILES = {"F3_test1_labels.npy": ("892a43aa-2120-4ed8-9f23-624624d219dc", 35751128),
            "F3_test1_seismic.npy": ("c8468d09-9b04-4929-9bf8-fd24c679cb70", 286008128),
            "F3_test2_labels.npy": ("a54f0bb6-165a-4e54-9386-ac68b0ff7f55", 30651128),
            "F3_test2_seismic.npy": ("0ea732a0-4a0a-422f-8436-e9b8b2727005", 245208128),
            "F3_train_labels.npy": ("50586f98-4718-4afc-9687-c7d78f9bcdfe", 71680883),
            "F3_train_seismic.npy": ("554e0f3f-0fe1-4976-aac7-99984f5b688c", 573446168)}
F3_SPLIT_HASH = "c306d22f0d28d145"
F3_WELLS = __F3_WELLS__
F3_TOML = __F3_TOML__

def setup_f3():
    """F3 (Alaudah et al. 2019, Zenodo 3755060; Mendeley 10.17632/gnvyh3msrj.1, CC BY 4.0), rebuilt exactly as locally."""
    import urllib.request
    src = Path(os.environ.get("PHASE1_F3_SRC", "/tmp/f3_src")); src.mkdir(parents=True, exist_ok=True)
    w = Path(os.environ.get("PHASE1_F3_WORK", "/tmp/f3_work")); w.mkdir(parents=True, exist_ok=True)
    for name, (fid, size) in F3_FILES.items():
        dst = src / name
        if dst.exists() and dst.stat().st_size == size: continue
        print(f"downloading {name} ({size / 1e6:.0f} MB) ...", flush=True)
        req = urllib.request.Request(f"https://data.mendeley.com/public-files/datasets/gnvyh3msrj/files/{fid}/file_downloaded",
                                     headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=120) as r, open(dst, "wb") as fo: shutil.copyfileobj(r, fo, 16 << 20)
        if dst.stat().st_size != size: raise RuntimeError(f"{name}: got {dst.stat().st_size} bytes, expected {size}")
    if not (w / "f3_labels.npy").exists():
        for kind, dt in (("seismic", np.float32), ("labels", np.uint8)):
            v = np.zeros((601, 901, 255), dt)
            v[:200, :701] = np.load(src / f"F3_test1_{kind}.npy"); v[200:, :701] = np.load(src / f"F3_train_{kind}.npy")
            v[:, 701:] = np.load(src / f"F3_test2_{kind}.npy"); np.save(w / f"f3_{kind}.npy", v); del v
    (w / "f3.toml").write_text(F3_TOML)
    seis, labs, cfgp = w / "f3_seismic.npy", w / "f3_labels.npy", w / "f3.toml"
    if not (w / "audit" / "split.json").exists():
        r = subprocess.run([sys.executable, str(CODE / "parihaka_audit.py"), "--seismic", str(seis), "--labels", str(labs),
                            "--config", str(cfgp), "--out", str(w / "audit")], capture_output=True, text=True)
        if r.returncode: print(r.stdout[-2000:], r.stderr[-3000:]); raise RuntimeError("F3 audit failed")
    got = json.loads((w / "audit" / "split.json").read_text()).get("hash")
    if got != F3_SPLIT_HASH: raise RuntimeError(f"F3 split hash {got} != {F3_SPLIT_HASH}")
    wd = w / "wells"; wd.mkdir(exist_ok=True)
    for wname, want in F3_WELLS.items():
        n, f = wname.split("_")[1][1:], wname.split("_")[2][1:].split(".")[0]; wp = wd / wname
        if not wp.exists():
            r = subprocess.run([sys.executable, str(CODE / "wells.py"), "--labels", str(labs), "--config", str(cfgp), "--split",
                                str(w / "audit" / "split.json"), "--fold", f, "--n", n, "--mode", "random", "--out", str(wp)], capture_output=True, text=True)
            if r.returncode: print(r.stderr[-3000:]); raise RuntimeError("F3 wells failed")
        d = np.load(wp); h = hashlib.md5()
        for k in sorted(d.files): h.update(k.encode()); h.update(np.ascontiguousarray(d[k]).tobytes())
        if h.hexdigest()[:12] != want: raise RuntimeError(f"{wname}: content hash {h.hexdigest()[:12]} != {want}")
    print("F3 rebuilt: split hash", got, "| well sets match the local run")
    return dict(seis=seis, labs=labs, cfg=cfgp, split=w / "audit" / "split.json", lin=w / "audit" / "lineament_map.npy", wells=wd)

def setup_parihaka():
    return dict(seis=[p for p in find("*data_train*.npz")][0], labs=[p for p in find("*labels_train*.npz")][0], cfg=CODE / "phase1.toml",
                split=CODE / "split" / "split.json", lin=CODE / "split" / "lineament_map.npy", wells=CODE / "wells")

if PHASE == "eval":
    calib = json.loads((OUT / "calibration.json").read_text())
    shift = calib["synthetic_validation"]["candidate_shift"]; members = calib["members"]
    nets = []
    for m in range(N_MEMBERS):
        net = UNet3D(5, 1, BASE_CH).to(DEV); net.load_state_dict(torch.load(OUT / "models" / f"xsurv_m{m}_s{STEPS}.pt", map_location=DEV)); nets.append(net)
    for ds in DATASETS:
        D = setup_f3() if ds == "f3" else setup_parihaka()
        cfg = tomllib.loads(Path(D["cfg"]).read_text()); split = json.loads(Path(D["split"]).read_text()); dec = cfg["decision"]
        order = cfg["parihaka"]["axis_order"]; t0 = time.time()
        lab_full = to_il_xl_z(load_array(str(D["labs"])), order, []); n_il, n_xl, n_z = lab_full.shape
        z0, z1 = dec["eval_window_samples"]; z1 = n_z if z1 == -1 else min(z1, n_z); nz = z1 - z0; L = int(np.ceil(nz / 8) * 8)
        lut = reservoir_lut(cfg, lab_full); res = lut[np.asarray(lab_full[:, :, z0:z1]).astype(np.int64)]; del lab_full
        sf = to_il_xl_z(load_array(str(D["seis"])), order, [])
        s = np.array(sf[:, :, z0:z1], np.float32); del sf
        s = pad_L(np.clip(s / (s.std() + 1e-9), -5, 5).astype(np.float16), L)
        H, A, spc = dec["net_thickness_samples"], dec["min_footprint_traces"], dec["candidate_spacing_traces"]
        lat = np.zeros((n_il, n_xl), bool); lat[spc // 2::spc, spc // 2::spc] = True
        sc_true = success_counts(res, H, A)
        print(f"{ds}: {n_il} x {n_xl} x {nz} (window {z0}-{z1}), split {split.get('hash')}, loaded in {time.time() - t0:.0f} s")
        for fold in FOLDS:
            test, _ = fold_masks(split, fold, (n_il, n_xl)); cand = np.nonzero(lat & test)
            btest = [b for b in split["blocks"] if b["fold"] == fold]
            for tag in TAGS:
                name = f"{ds}_{tag}_f{fold}"
                if (OUT / "runs" / f"{name}.json").exists(): print(name, "done already"); continue
                W = np.load(Path(D["wells"]) / f"wells_{tag}_f{fold}.npz")
                M = maps_from_wells(W["il"], W["xl"], lut[W["facies"][:, z0:z1].astype(np.int64)], (n_il, n_xl), split["blocks"], int(split["buffer_traces"]), L)
                Ps = [apply_platt(predict(nets[m], s, M, nz), members[m]["platt_a"], members[m]["platt_b"]) for m in range(N_MEMBERS)]
                pt, vols, mres = simulate(Ps, H, A, cand, btest, [SEED, fold, 12345]); del Ps
                tm = test[..., None] & np.ones((1, 1, nz), bool)
                vox = float(((mres[tm].astype(np.float64) - res[tm]) ** 2).mean())
                p = apply_platt(np.clip(pt, 0.02, 0.98), 1.0, shift)
                y = (sc_true[cand] >= H).astype(float)
                print(f"{name}: candidate Brier {((p - y) ** 2).mean():.3f}, voxel Brier {vox:.4f} ({time.time() - t0:.0f} s)")
                rec = {"n": int(len(p)), "ci0": int(cand[0][0]), "p": np.round(p, 4).tolist(), "vol": np.round(vols, 3).tolist(), "voxel_brier": vox}
                (OUT / "runs").mkdir(exist_ok=True); (OUT / "runs" / f"{name}.json").write_text(json.dumps(rec))
                print("XS_RUN " + name + " " + json.dumps(rec, separators=(",", ":")))
    print("xsurv eval done")
