# %% [markdown]
# # Phase 1 — 3D U-Net ensemble on Parihaka (split-v1)
#
# Trains a small 3D U-Net ensemble that reads the seismic and predicts the facies, turns its
# reservoir (Slope Valley) probabilities into equiprobable realizations, and scores them **with the
# same `scoring.py` as every baseline**, on the frozen split-v1 test blocks. Then it pools the folds and
# compares, candidate by candidate, with the map benchmark and the seismic-attribute baseline.
#
# **What the model is allowed to see (state this in any write-up).** For test fold *f*:
# - seismic everywhere (it is available over the whole survey in real life);
# - facies labels only outside fold *f*'s test blocks **and** their 32-trace buffer;
# - two blocks of fold *f+1* (the two with most reservoir), plus their buffer, are kept out of training
#   and used only for early stopping and calibration.
#
# That is the "interpreted neighbouring acreage" setting: much more label information than 5–40 wells.
# The information-matched baseline is therefore the **dense map benchmark** (`map_n300`: kriging from 300
# pseudo-wells spread over the same training area); the 5/15/40-well map runs are shown for context.
#
# **How to run on Kaggle**
# 1. Add the dataset you uploaded (it must contain `data_train.npz`, `labels_train.npz` and
#    `phase1_kaggle.zip` or its unzipped folder). *Add Input* → *Your Datasets*.
# 2. *Settings* → *Accelerator* → **GPU T4 x2** or **GPU P100**. Internet can stay off.
# 3. *Save Version* → **Save & Run All (Commit)**. It runs in the background (about 3 h for 4 folds ×
#    3 members); you can close the tab. Outputs appear under the version's *Output* tab as
#    `unet_out/` — download `unet_out.zip`.
#
# **How to run on Google Colab** (if Kaggle's GPU queue is stuck)
# 1. Open `unet_ensemble_colab.ipynb` in Colab (*File → Upload notebook*). That version carries the code bundle
#    inside it and downloads the Parihaka files from Mendeley Data itself (sizes are checked), so nothing else
#    needs uploading.
# 2. *Runtime → Change runtime type → T4 GPU*, then *Runtime → Run all*, and allow Drive access when asked.
# 3. Keep the tab open (the free tier stops when it is closed or left idle too long). Models and scores are
#    saved to `My Drive/phase1_colab/unet_out` as they finish, so if Colab disconnects, just *Run all* again:
#    finished members and folds are skipped. Without Drive access it still runs, saving to `/content/unet_out`.
#
# Quick check first? Set `FOLDS = [3]` and `STEPS = 300` in the settings cell and run interactively.

# %%
# ---------------------------------------------------------------- settings
import os
FOLDS        = [0, 1, 2, 3]   # test folds to run (fold 3 is the hard one for the map benchmark)
N_MEMBERS    = 3              # ensemble members per fold
STEPS        = 1200           # training steps per member (validation loss bottoms out by ~500-1000)
BATCH        = 4
PATCH        = 64             # lateral patch size (traces) for training; the full time window is used
INFER_PATCH  = 128            # lateral patch size for prediction (fully convolutional)
BASE_CH      = 16             # U-Net width
LR           = 2e-3
Z_PAD        = 16             # samples of context above and below the evaluation window
VAL_EVERY    = 250
N_VAL_PATCH  = 24
R_PER_MEMBER = 8              # realizations per member -> N_MEMBERS * R_PER_MEMBER in total
PFIELD_SIGMA = 8.0            # lateral correlation (traces) of the realization thresholds
SEED         = 20261124
SMOKE = os.environ.get("PHASE1_SMOKE") == "1"   # tiny CPU run used to test this notebook
if SMOKE:
    FOLDS, N_MEMBERS, STEPS, BATCH, PATCH, INFER_PATCH, BASE_CH = [0], 2, 6, 2, 32, 64, 4
    VAL_EVERY, N_VAL_PATCH, R_PER_MEMBER = 3, 2, 2

# %%
# ---------------------------------------------------------------- locate inputs
import glob, json, shutil, subprocess, sys, time, zipfile  # noqa: E401
from pathlib import Path
import numpy as np
from scipy import ndimage

INPUT = Path(os.environ.get("PHASE1_INPUT", "/kaggle/input"))
WORK = Path(os.environ.get("PHASE1_WORK", "/kaggle/working"))
TMP = Path(os.environ.get("PHASE1_TMP", "/tmp/phase1_real"))
UNZIP = WORK / "bundle"
IN_COLAB = "google.colab" in sys.modules
# Parihaka on Mendeley Data (doi 10.17632/gnvyh3msrj.1): the exact files used for every baseline
MENDELEY = {"parihaka_data_train.npz": ("2777ae64-68e3-4cb0-aae4-588b30b7009c", 1715555445),
            "parihaka_labels_train.npz": ("0a0ac0af-10ab-47c3-83ac-f38fb0090d4a", 7160425)}
if IN_COLAB:
    import base64, urllib.request
    INPUT = Path("/content/input"); INPUT.mkdir(exist_ok=True)
    WORK = Path("/content")
    try:
        from google.colab import drive
        drive.mount("/content/drive")
        WORK = Path("/content/drive/MyDrive/phase1_colab"); WORK.mkdir(parents=True, exist_ok=True)
    except Exception as e:
        print("Drive not mounted (", e, ") -> outputs go to /content/unet_out and are lost if Colab disconnects")
    for f in (WORK.iterdir() if WORK != Path("/content") else []):   # inputs already on Drive: copy locally
        if f.is_file() and (f.suffix == ".npz" or f.name == "phase1_kaggle.zip"):
            dst = INPUT / f.name
            if not dst.exists() or dst.stat().st_size != f.stat().st_size:
                print("copying", f.name, "from Drive ..."); shutil.copy(f, dst)
    if not (INPUT / "phase1_kaggle.zip").exists() and globals().get("BUNDLE_B64"):
        (INPUT / "phase1_kaggle.zip").write_bytes(base64.b64decode(BUNDLE_B64))
    for name, (fid, size) in MENDELEY.items():
        dst = INPUT / name
        if (dst.exists() and dst.stat().st_size == size) or (not dst.exists() and any(
                f.name != name for f in INPUT.glob("*" + name.split("_", 1)[1]))):
            continue   # already here (or another copy of it was supplied, e.g. through Drive)
        url = f"https://data.mendeley.com/public-files/datasets/gnvyh3msrj/files/{fid}/file_downloaded"
        print(f"downloading {name} ({size / 1e9:.2f} GB) from Mendeley Data ...", flush=True); t1 = time.time()
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=120) as r, open(dst, "wb") as fo:
            shutil.copyfileobj(r, fo, 16 << 20)
        got = dst.stat().st_size
        if got != size:
            raise RuntimeError(f"{name}: got {got} bytes, expected {size}. Run this cell again.")
        print(f"  done in {time.time() - t1:.0f} s")
    UNZIP, TMP = Path("/content/bundle"), Path("/content/phase1_real")
OUT = WORK / "unet_out"; OUT.mkdir(parents=True, exist_ok=True)

def find(pattern, required=True):
    hits = sorted(p for p in INPUT.rglob(pattern) if "__MACOSX" not in p.parts)
    if not hits and required:
        raise FileNotFoundError(f"No file matching {pattern} under {INPUT}. Did you add the dataset?")
    return hits

# the code bundle: either already unzipped by Kaggle, or a zip we extract
code_hits = [p.parent for p in find("scoring.py", required=False)]
if not code_hits:
    zp = find("phase1_kaggle.zip")[0]
    zipfile.ZipFile(zp).extractall(UNZIP)
    code_hits = [p.parent for p in UNZIP.rglob("scoring.py")]
CODE = code_hits[0]
BUNDLE = CODE  # split, lineament, wells and benchmark scores sit next to the code
sys.path.insert(0, str(CODE))
SEIS = [p for p in find("*data_train*.npz", required=False) + find("*seismic*.npy", required=False)][0]
LABS = [p for p in find("*labels_train*.npz", required=False) + find("*labels*.npy", required=False)][0]
CFG_PATH = BUNDLE / "phase1.toml"
SPLIT_PATH = BUNDLE / "split" / "split.json"
LIN_PATH = BUNDLE / "split" / "lineament_map.npy"
print("code:", CODE); print("seismic:", SEIS); print("labels:", LABS)

import tomllib
from parihaka_audit import load_array, to_il_xl_z
from wells import fold_masks
from scoring import reservoir_lut
from baseline_ik import correlated_uniform

cfg = tomllib.loads(CFG_PATH.read_text())
split = json.loads(SPLIT_PATH.read_text())
dec = cfg["decision"]; order = cfg["parihaka"]["axis_order"]
print("split hash:", split.get("hash", "?"), "| H =", dec["net_thickness_samples"],
      "| window", dec["eval_window_samples"])

# %%
# ---------------------------------------------------------------- load and crop the data
t0 = time.time()
lab_full = to_il_xl_z(load_array(str(LABS)), order, [])
n_il, n_xl, n_z = lab_full.shape
z0, z1 = dec["eval_window_samples"]; z1 = n_z if z1 == -1 else min(z1, n_z)
zp0, zp1 = max(0, z0 - Z_PAD), min(n_z, z1 + Z_PAD)
L = int(np.ceil((zp1 - zp0) / 8) * 8)          # depth the network sees (multiple of 8)
off = z0 - zp0                                   # window start inside the network's depth axis
lut = reservoir_lut(cfg, lab_full)               # label value -> is reservoir
lab = np.asarray(lab_full[:, :, zp0:zp1])
values = np.unique(lab)
K = len(values)
cls_of = np.full(int(values.max()) + 1, 255, np.uint8); cls_of[values] = np.arange(K)
res_classes = [k for k, v in enumerate(values) if lut[v]]
target = np.full((n_il, n_xl, L), 255, np.uint8); target[:, :, :zp1 - zp0] = cls_of[lab]
res_window = lut[np.asarray(lab_full[:, :, z0:z1]).astype(np.int64)]  # truth, for checks only
del lab, lab_full

seis_full = to_il_xl_z(load_array(str(SEIS)), order, [])
assert seis_full.shape == (n_il, n_xl, n_z), f"seismic {seis_full.shape} vs labels {(n_il, n_xl, n_z)}"
s = np.asarray(seis_full[:, :, zp0:zp1], np.float32); del seis_full
s /= s.std() + 1e-9; np.clip(s, -5, 5, out=s)
seis = np.zeros((n_il, n_xl, L), np.float16); seis[:, :, :zp1 - zp0] = s; del s
zchan = np.linspace(0, 1, L, dtype=np.float32)
res_col = np.isin(target, res_classes).any(-1)   # columns with any reservoir (to oversample them in training)
print(f"volume {n_il} x {n_xl} x {n_z}; network depth {L} (samples {zp0}-{zp0 + L}); {K} classes, reservoir "
      f"classes {res_classes} (label values {[int(values[k]) for k in res_classes]}); loaded in {time.time() - t0:.0f} s")

# %%
# ---------------------------------------------------------------- model
import torch, torch.nn as nn, torch.nn.functional as F
DEV = "cuda" if torch.cuda.is_available() else "cpu"
AMP = DEV == "cuda"
print("device:", DEV, torch.cuda.get_device_name(0) if AMP else "")

def block(cin, cout):
    return nn.Sequential(nn.Conv3d(cin, cout, 3, padding=1, bias=False), nn.GroupNorm(min(8, cout // 2), cout), nn.ReLU(inplace=True),
                         nn.Conv3d(cout, cout, 3, padding=1, bias=False), nn.GroupNorm(min(8, cout // 2), cout), nn.ReLU(inplace=True))

class UNet3D(nn.Module):
    def __init__(self, cin=2, k=6, b=16):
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
        return self.head(x)

def to_input(sp):  # (B, il, xl, L) float16 numpy -> (B, 2, il, xl, L) tensor
    b = torch.from_numpy(sp.astype(np.float32))
    z = torch.from_numpy(zchan).view(1, 1, 1, -1).expand_as(b)
    return torch.stack([b, z], 1).to(DEV)

# %%
# ---------------------------------------------------------------- patches, training, prediction
def column_pool(mask2d):
    i, x = np.nonzero(mask2d); return np.column_stack([i, x])

def sample_patches(rng, n, cols_any, cols_res, allowed, P, augment=True):
    xs, ys = [], []
    for _ in range(n):
        pool = cols_res if (len(cols_res) and rng.random() < 0.5) else cols_any
        ci, cx = pool[rng.integers(len(pool))]
        i0 = int(np.clip(ci - P // 2, 0, n_il - P)); x0 = int(np.clip(cx - P // 2, 0, n_xl - P))
        sp = seis[i0:i0 + P, x0:x0 + P].astype(np.float32)
        tp = target[i0:i0 + P, x0:x0 + P].copy()
        tp[~allowed[i0:i0 + P, x0:x0 + P]] = 255          # loss only where labels may be used
        if augment:
            if rng.random() < 0.5: sp, tp = sp[::-1], tp[::-1]
            if rng.random() < 0.5: sp, tp = sp[:, ::-1], tp[:, ::-1]
            sp = sp * rng.uniform(0.8, 1.25)
        xs.append(np.ascontiguousarray(sp)); ys.append(np.ascontiguousarray(tp))
    return np.stack(xs), np.stack(ys)

def val_loss(net, vx, vy):
    net.eval(); tot = n = 0.0
    with torch.no_grad(), torch.autocast(DEV, enabled=AMP):
        for k in range(0, len(vx), BATCH):
            lg = net(to_input(vx[k:k + BATCH])).float()
            y = torch.from_numpy(vy[k:k + BATCH].astype(np.int64)).to(DEV)
            m = (y != 255).sum().item()
            if m:
                tot += F.cross_entropy(lg, y, ignore_index=255, reduction="sum").item(); n += m
    net.train(); return tot / max(n, 1)

def train_member(fold, member, train_ok, val_cols_mask, log):
    rng = np.random.default_rng([SEED, fold, member]); torch.manual_seed(SEED + 100 * fold + member)
    cols_any, cols_res = column_pool(train_ok), column_pool(train_ok & res_col)
    v_any, v_res = column_pool(val_cols_mask), column_pool(val_cols_mask & res_col)
    vx, vy = sample_patches(np.random.default_rng([SEED, fold, 999]), N_VAL_PATCH, v_any, v_res, val_cols_mask, PATCH, False)
    net = UNet3D(2, K, BASE_CH).to(DEV)
    opt = torch.optim.AdamW(net.parameters(), lr=LR, weight_decay=1e-4)
    sched = torch.optim.lr_scheduler.OneCycleLR(opt, max_lr=LR, total_steps=STEPS, pct_start=0.1)
    scaler = torch.amp.GradScaler(enabled=AMP)
    best, best_state, t0 = np.inf, None, time.time()
    for step in range(1, STEPS + 1):
        xb, yb = sample_patches(rng, BATCH, cols_any, cols_res, train_ok, PATCH)
        with torch.autocast(DEV, enabled=AMP):
            loss = F.cross_entropy(net(to_input(xb)).float(), torch.from_numpy(yb.astype(np.int64)).to(DEV), ignore_index=255)
        opt.zero_grad(set_to_none=True); scaler.scale(loss).backward(); scaler.step(opt); scaler.update(); sched.step()
        if step % VAL_EVERY == 0 or step == STEPS:
            vl = val_loss(net, vx, vy)
            if vl < best:
                best, best_state = vl, {k: v.detach().cpu().clone() for k, v in net.state_dict().items()}
            msg = f"fold {fold} member {member} step {step}: train {loss.item():.4f} val {vl:.4f} ({time.time() - t0:.0f} s)"
            print(msg); log.write(msg + "\n"); log.flush()
    net.load_state_dict(best_state); return net, best

def predict_reservoir(net):
    """P(reservoir) over the whole volume, (il, xl, window) float32, blended overlapping patches."""
    net.eval(); P = INFER_PATCH; st = max(8, P * 3 // 4)
    acc = np.zeros((n_il, n_xl, L), np.float32); wsum = np.zeros((n_il, n_xl, 1), np.float32)
    ramp = np.minimum(np.arange(P) + 1, np.arange(P)[::-1] + 1).astype(np.float32)
    w2 = np.minimum.outer(ramp, ramp)[..., None]
    starts = lambda n: sorted(set(list(range(0, max(n - P, 0) + 1, st)) + [max(n - P, 0)]))
    with torch.no_grad(), torch.autocast(DEV, enabled=AMP):
        for i0 in starts(n_il):
            for x0 in starts(n_xl):
                sp = seis[i0:i0 + P, x0:x0 + P][None]
                pr = torch.softmax(net(to_input(sp)).float(), 1)[0, res_classes].sum(0).cpu().numpy()
                ww = w2[:sp.shape[1], :sp.shape[2]]
                acc[i0:i0 + P, x0:x0 + P] += pr * ww; wsum[i0:i0 + P, x0:x0 + P] += ww
    net.train()
    return (acc / wsum)[:, :, off:off + (z1 - z0)]

def fit_platt(p, y, iters=50):
    """p' = sigmoid(a * logit(p) + b), fitted by Newton's method on (p, y)."""
    x = np.log(np.clip(p, 1e-6, 1 - 1e-6) / np.clip(1 - p, 1e-6, 1)).astype(np.float64)
    a, b = 1.0, 0.0
    for _ in range(iters):
        q = 1 / (1 + np.exp(-(a * x + b))); g = q - y; w = q * (1 - q) + 1e-9
        Hm = np.array([[np.sum(w * x * x), np.sum(w * x)], [np.sum(w * x), np.sum(w)]])
        step = np.linalg.solve(Hm + 1e-6 * np.eye(2), np.array([np.sum(g * x), np.sum(g)]))
        a, b = a - step[0], b - step[1]
        if np.abs(step).max() < 1e-6: break
    return float(a), float(b)

def apply_platt(p, a, b):
    x = np.log(np.clip(p, 1e-6, 1 - 1e-6) / np.clip(1 - p, 1e-6, 1))
    return (1 / (1 + np.exp(-(a * x + b)))).astype(np.float32)

# %%
# ---------------------------------------------------------------- run the folds
def well_sets(fold):
    return {p.stem.split("_")[1]: p for p in sorted((BUNDLE / "wells").glob(f"wells_n*_f{fold}.npz"))}

def run_scoring(fold, tag, wells_path, cache):
    cmd = [sys.executable, str(CODE / "scoring.py"), "--labels", str(LABS), "--config", str(CFG_PATH),
           "--split", str(SPLIT_PATH), "--fold", str(fold), "--wells", str(wells_path), "--lineament", str(LIN_PATH),
           "--realizations", str(TMP), "--window-only", "--name", "unet", "--model-cache", str(cache),
           "--out", str(OUT / "scores" / f"unet_{tag}_f{fold}")]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stdout[-2000:], r.stderr[-4000:]); raise RuntimeError("scoring failed")

(OUT / "models").mkdir(exist_ok=True)
log = open(OUT / "train_log.txt", "a")
for fold in FOLDS:
    done = [OUT / "scores" / f"unet_{tag}_f{fold}" / "scores.json" for tag in well_sets(fold)]
    if done and all(d.exists() for d in done):
        print(f"fold {fold}: already scored, skipping"); continue
    vfold = (fold + 1) % split.get("n_folds", 4)
    test, keep_test = fold_masks(split, fold, (n_il, n_xl))
    vblocks = sorted((b for b in split["blocks"] if b["fold"] == vfold),
                     key=lambda b: -res_col[b["il0"]:b["il1"], b["xl0"]:b["xl1"]].mean())[:2]
    vtest = np.zeros((n_il, n_xl), bool)
    for b in vblocks:
        vtest[b["il0"]:b["il1"], b["xl0"]:b["xl1"]] = True
    buf = int(split["buffer_traces"])
    keep_val = ~ndimage.maximum_filter(vtest, size=2 * buf + 1, mode="constant")
    train_ok = keep_test & keep_val
    print(f"\n=== fold {fold}: training labels on {train_ok.mean():.0%} of the survey; validation blocks "
          f"{[b['block'] for b in vblocks]} (fold {vfold})")
    Ps, calib = [], []
    for m in range(N_MEMBERS):
        ck = OUT / "models" / f"unet_f{fold}_m{m}_s{STEPS}.pt"
        if ck.exists():
            net = UNet3D(2, K, BASE_CH).to(DEV); net.load_state_dict(torch.load(ck, map_location=DEV)); best = float("nan")
            print("loaded", ck.name)
        else:
            net, best = train_member(fold, m, train_ok, vtest & keep_test, log)
            torch.save(net.state_dict(), ck)
        P = predict_reservoir(net); del net
        if AMP: torch.cuda.empty_cache()
        # calibrate on the validation blocks (never the test blocks)
        vi, vx = np.nonzero(vtest & keep_test)
        rs = np.random.default_rng([SEED, fold, m, 7]); k = rs.choice(len(vi), min(len(vi), 20000), replace=False)
        pa, pb = fit_platt(P[vi[k], vx[k]].ravel(), res_window[vi[k], vx[k]].ravel().astype(float))
        if not 0.05 <= pa <= 20:
            print(f"  WARNING member {m}: Platt slope {pa:.2f} is implausible (model barely trained?); clipped")
            pa = float(np.clip(pa, 0.05, 20))
        Ps.append(apply_platt(P, pa, pb)); calib.append({"member": m, "val_ce": best, "platt_a": pa, "platt_b": pb})
        print(f"member {m}: Platt a={pa:.2f} b={pb:.2f}")
        del P
    # realizations: each member's calibrated P, thresholded by a laterally correlated, column-constant field
    shutil.rmtree(TMP, ignore_errors=True); TMP.mkdir(parents=True)
    rng = np.random.default_rng([SEED, fold, 12345])
    for m, Pm in enumerate(Ps):
        for r in range(R_PER_MEMBER):
            U = correlated_uniform(rng, (n_il, n_xl, 1), PFIELD_SIGMA, 0.0)
            np.save(TMP / f"real_m{m}_{r:03d}.npy", (U < Pm).astype(np.uint8))
    ti, tx = np.nonzero(test)
    Pmean = np.mean(Ps, 0)
    np.savez_compressed(OUT / f"prob_test_f{fold}.npz", il=ti.astype(np.int16), xl=tx.astype(np.int16),
                        p=Pmean[ti, tx].astype(np.float16), window=np.array([z0, z1]))
    del Ps, Pmean
    cache = OUT / "cache" / f"unet_f{fold}.npz"
    for tag, wp in well_sets(fold).items():
        run_scoring(fold, tag, wp, cache)
        sj = json.loads((OUT / "scores" / f"unet_{tag}_f{fold}" / "scores.json").read_text())["results"]["unet"]
        print(f"fold {fold} [{tag} wells]: Brier {sj['brier']:.3f}  AUC {sj['auc']:.3f}  top-20% {sj['top20pct_hit_rate']:.2f}")
    shutil.rmtree(TMP, ignore_errors=True)
    (OUT / f"calibration_f{fold}.json").write_text(json.dumps(calib, indent=2))
log.close()
shutil.rmtree(OUT / "cache", ignore_errors=True)   # big; re-creatable from the saved models

# %%
# ---------------------------------------------------------------- pool and compare with the baselines
def pool(tag, ref_model, ref_dir_glob, out_name):
    runs = [str(OUT / "scores" / f"unet_{tag}_f{f}") for f in FOLDS]
    refs = [p for f in FOLDS for p in glob.glob(str(BUNDLE / "bench" / f"{ref_dir_glob}_f{f}"))]
    cmd = [sys.executable, str(CODE / "pool_scores.py"), "--runs", *runs, "--model", "unet", "--out", str(OUT / out_name)]
    if len(refs) == len(runs):
        cmd += ["--ref-runs", *refs, "--ref-model", ref_model]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-3000:]); return None
    return json.loads((OUT / out_name / "pooled.json").read_text())

rows = []
for tag in sorted({p.name.split("_")[1] for p in (OUT / "scores").glob("unet_*")}, key=lambda t: int(t[1:])):
    for ref_model, ref_glob in [("ik_mapblk", f"mapblk_{tag}"), ("ik_map", f"map_{tag}"), ("ik_mapseisblk", f"mapseisblk_{tag}")]:
        d = pool(tag, ref_model, ref_glob, f"pooled_unet_{tag}_vs_{ref_model}")
        if d is None or "paired_vs_reference" not in d: continue
        pv, u, rf = d["paired_vs_reference"], d["results"]["unet"], d["paired_vs_reference"]["reference_scores"]
        rows.append([f"{tag[1:]} wells", ref_model, u["auc"], rf["auc"], u["brier"], rf["brier"],
                     pv["delta_brier"], pv["delta_brier_ci95"], pv["delta_regret_per_candidate"], pv["delta_regret_ci95"]])

print(f"\nU-Net ensemble vs baselines, folds {FOLDS} (Δ < 0 = U-Net better)")
print(f"{'conditioning':>13} {'reference':>11} {'AUC unet':>9} {'AUC ref':>8} {'Brier unet':>11} {'Brier ref':>10} {'Δ Brier [95% CI]':>26} {'Δ regret [95% CI]':>26}")
for r in rows:
    print(f"{r[0]:>13} {r[1]:>11} {r[2]:9.3f} {r[3]:8.3f} {r[4]:11.3f} {r[5]:10.3f} "
          f"{r[6]:+8.4f} [{r[7][0]:+.4f}, {r[7][1]:+.4f}] {r[8]:+8.4f} [{r[9][0]:+.4f}, {r[9][1]:+.4f}]")
(OUT / "summary.json").write_text(json.dumps({"folds": FOLDS, "settings": {k: globals()[k] for k in
    ["N_MEMBERS", "STEPS", "BATCH", "PATCH", "BASE_CH", "LR", "R_PER_MEMBER", "PFIELD_SIGMA", "SEED"]},
    "rows": rows}, indent=2, default=float))
print("\nThe U-Net is the same model whatever the well set: the rows differ in the baseline it is paired with and in "
      "the distance/lineament covariates. ik_mapblk with 300 wells is the information-matched, strongest comparison.")

# %%
# ---------------------------------------------------------------- package the outputs
shutil.make_archive(str(WORK / "unet_out"), "zip", OUT)
print("done ->", WORK / "unet_out.zip", f"({(WORK / 'unet_out.zip').stat().st_size / 1e6:.0f} MB)")
# compact copy of the per-candidate predictions (lets the results be rebuilt elsewhere if files are lost)
import csv as _csv
_c = {p.parent.name: [[r["il"], r["xl"], round(float(r["unet"]), 4)] for r in _csv.DictReader(open(p))]
      for p in sorted((OUT / "scores").glob("unet_n15_f*/candidates.csv"))}
print("CANDS_JSON=" + json.dumps(_c))
