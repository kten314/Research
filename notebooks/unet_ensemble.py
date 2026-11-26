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
CONDITION_ON_WELLS = False    # True: also feed kriged well maps (from the 300 pseudo-wells) as input channels
COND_WELLS, COND_RANGE, COND_NUGGET = 300, 3200.0, 0.05   # well set, kriging range (traces), nugget for those maps
WELL_MATCHED = False          # with CONDITION_ON_WELLS: train on maps from every well set (5/15/40/300 wells, one picked at
                              # random per patch) and predict each test fold once per well set from that set's maps, scored
                              # against the same set -> a like-for-like curve against kriging over the number of wells
RESIDUAL_PRIOR = False        # with CONDITION_ON_WELLS: start from the kriged prior and learn corrections (did worse in development; off)
CAND_CALIB = True             # shift P(success) on the logit scale to fit the validation blocks' candidates (>= 40 needed)
TTA = True                    # average predictions over the 4 lateral flips
VAL_RULE = "fold"             # validation blocks: "fold" = all of fold f+1 (representative: folds were stratified),
                              # or "most_reservoir" = the 2 of fold f+1 with most reservoir (v1 and unetc; success rate
                              # in those pairs was 0.44-0.54 against 0.22-0.27 per fold, so not representative)
TRAIN_FRAC = 1.0              # fraction of the training blocks whose labels (and wells) may be used (data scaling)
SCALING_GRID = None           # e.g. [(0.25, 1200), (0.5, 1200), (1.0, 300), (1.0, 1200), (1.0, 4800)]: (TRAIN_FRAC, STEPS)
                              # runs, 1 member each, named NAME_d{pct}_s{steps}; None = the normal single run
DATASET = "parihaka"          # "parihaka" (Phase1 Kaggle dataset) or "f3" (downloaded from Mendeley and rebuilt here)
SCORE_TAGS = None             # well sets to score against (e.g. ["n15"]); None = all. The model is the same for every
                              # well set, so one is enough for scaling points (the others only change covariates)
SMOKE = os.environ.get("PHASE1_SMOKE") == "1"   # tiny CPU run used to test this notebook
if SMOKE:
    FOLDS, N_MEMBERS, STEPS, BATCH, PATCH, INFER_PATCH, BASE_CH = [0], 2, 6, 2, 32, 64, 4
    VAL_EVERY, N_VAL_PATCH, R_PER_MEMBER, COND_WELLS = 3, 2, 2, 15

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
RESIDUAL_PRIOR = RESIDUAL_PRIOR and CONDITION_ON_WELLS
WELL_MATCHED = WELL_MATCHED and CONDITION_ON_WELLS
NAME = (("unetr" if RESIDUAL_PRIOR else "unetc" if CONDITION_ON_WELLS else "unet") + ("w" if WELL_MATCHED else "")
        + ("f" if VAL_RULE == "fold" else "") + ("_f3" if DATASET == "f3" else ""))
OUT = WORK / f"{NAME}_out"; OUT.mkdir(parents=True, exist_ok=True)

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
WELLS_DIR = BUNDLE / "wells"
if DATASET == "f3":
    # F3 Netherlands facies benchmark (Alaudah et al. 2019, Zenodo 3755060; Mendeley redistribution 10.17632/gnvyh3msrj.1,
    # CC BY 4.0). Rebuilt here exactly as in the local run: same files, assembly order, config, audit and well code.
    import hashlib, urllib.request
    F3_FILES = {"F3_test1_labels.npy": ("892a43aa-2120-4ed8-9f23-624624d219dc", 35751128),
                "F3_test1_seismic.npy": ("c8468d09-9b04-4929-9bf8-fd24c679cb70", 286008128),
                "F3_test2_labels.npy": ("a54f0bb6-165a-4e54-9386-ac68b0ff7f55", 30651128),
                "F3_test2_seismic.npy": ("0ea732a0-4a0a-422f-8436-e9b8b2727005", 245208128),
                "F3_train_labels.npy": ("50586f98-4718-4afc-9687-c7d78f9bcdfe", 71680883),
                "F3_train_seismic.npy": ("554e0f3f-0fe1-4976-aac7-99984f5b688c", 573446168)}
    F3_SPLIT_HASH = "c306d22f0d28d145"
    F3_WELLS = {"wells_n15_f0.npz": "8db4702a3791", "wells_n15_f1.npz": "ddf13cd8b263", "wells_n15_f2.npz": "9151cc88312e", "wells_n15_f3.npz": "600007adee7e", "wells_n300_f0.npz": "58419020b991", "wells_n300_f1.npz": "85124aecf583", "wells_n300_f2.npz": "d1f8fb51f8bf", "wells_n300_f3.npz": "33c54183867b", "wells_n40_f0.npz": "fc7f937373f8", "wells_n40_f1.npz": "f5261f9c3413", "wells_n40_f2.npz": "8fa6e70cb7de", "wells_n40_f3.npz": "41c9f1076475", "wells_n5_f0.npz": "4e78f2259dd8", "wells_n5_f1.npz": "adb956d5a269", "wells_n5_f2.npz": "3a282f17495e", "wells_n5_f3.npz": "07c0c5bb30c5"}
    F3_TOML = '# Phase 1 configuration — the machine-readable half of the decision spec\n# (claude/decision-spec.md in the project). Values marked DEFAULT are starting\n# points to revisit after the first audit run; values marked DECIDE need an owner.\n\n[decision]\n# Candidate drill locations: vertical wells on a regular lattice inside test blocks.\ncandidate_spacing_traces = 20          # DEFAULT\n# Evaluation window in samples (Parihaka is time-migrated, 4 ms sampling).\n# DECIDE after reading the vertical class profile from the audit.\n# -1 means "to the bottom of the volume".\neval_window_samples = [0, -1]    # F3: whole trace (REGISTRY rule)\n# Success rule: the well penetrates >= H samples of reservoir that belongs to a\n# connected body whose map footprint is >= A trace columns.\n# The audit sweeps these to show the success base rate for each pair.\nnet_thickness_sweep_samples = [5, 10, 15, 20, 25, 40]\nmin_footprint_sweep_traces = [1, 25, 100, 400]\n# v0.7 (2026-11-24): raised from 10 after the full-resolution audit. At H=10 nearly every trace that\n# hits Slope Valley succeeds (78%), so the test reduces to one boundary; at H=20 success among those\n# traces is 49% and the overall base rate 0.24 (below C=0.4: an uninformed model drills nothing).\nnet_thickness_samples = 20\nmin_footprint_traces = 25             # DECIDE\n# Simple payoff, normalised: drill if p_success > well_cost / success_value.\nsuccess_value = 1.0\nwell_cost = 0.4                       # adopted 2026-11-24: drill if P(success) > 0.4\n\n[parihaka]\n# F3 Netherlands facies benchmark (Alaudah et al. 2019; Zenodo 3755060), labels 0-5 top to bottom\nclass_names = ["Upper North Sea", "Middle North Sea", "Lower North Sea", "Rijnland/Chalk", "Scruff", "Zechstein"]\n# REGISTRY rule: smallest volume fraction among classes present in >= 25% of traces -> Scruff (0.0630 vs Rijnland/Chalk 0.0636)\nsand_prone = ["Scruff"]\nmixed = []\naxis_order = "il,xl,z"\n\n[holdout]\n# Lateral block grid over (inline, crossline); buffers are dropped from training.\ngrid = [4, 4]                         # DEFAULT\nbuffer_traces = 32                    # DEFAULT: must exceed model receptive field\nn_folds = 4\n# A block "contains reservoir" if at least this share of its traces has >= H reservoir samples.\n# Folds are stratified on this flag and on the high-discontinuity flag.\nmin_reservoir_share = 0.05\nseed = 20261124\n# Coherence window for the fault proxy used to flag blocks cut by discontinuities.\ncoherence_trace_halfwidth = 1         # 3x3 traces\ncoherence_window_samples = 11\n\n[volve]\n# Curve aliases, matched case-insensitively against LAS mnemonics.\naliases.GR = ["GR", "GR_ARC", "GRD", "GRC", "SGR", "CGR", "GR_CAL", "ARC_GR_RT", "ARC_GR_UNC_RT", "GRMA_ECO_RT", "GRMA", "GRM1"]\naliases.RHOB = ["RHOB", "DEN", "RHOZ", "DENS"]\naliases.NPHI = ["NPHI", "NEU", "TNPH", "NPOR"]\naliases.DT = ["DT", "AC", "DTC", "DTCO"]\naliases.PHI = ["PHIF", "PHIT", "PHIE", "PHI", "POR"]\naliases.VSH = ["VSH", "VSHALE", "VCL", "VCLAY", "VSH_GR"]\naliases.SW = ["SW", "SWE", "SWT"]\naliases.PERM = ["KLOGH", "KLOGH_NEW", "KLOG", "PERM", "KH"]\naliases.TVD = ["TVD", "TVDSS", "TVD_SS", "TVDE"]\naliases.SANDFLAG = ["SAND_FLAG"]\n# Truth priority: Equinor\'s SAND_FLAG curve where present, else these cutoffs.\n# Calibrated 2026-11-24 against SAND_FLAG over 29,588 Hugin samples in 10 wells:\n#   VSH <= 0.50 & PHIF >= 0.10 agrees 98.9% (0.40 & 0.10: 95.3%)\n#   GR-index alone (no porosity): best ~80% agreement; 0.35 matches the sand fraction (0.69 vs 0.71)\nvsh_max = 0.50\nphi_min = 0.10\ngr_index_max = 0.35\nrho_matrix = 2.65   # density porosity for wells with RHOB but no PHI curve\nrho_fluid = 1.0\n# Formation used for the net-reservoir summary when a tops file is supplied.\n# Names as written in Volve\'s Well_picks_Volve_v1.dat\ntarget_top = "Hugin Fm. VOLVE Top"\ntarget_base = "Hugin Fm. VOLVE Base"\n# A picked well with no target picks counts as "target absent" (zero net) only if it\n# was also picked at one of these deeper surfaces; otherwise the target was not reached.\nbelow_target = ["Sleipner Fm. Top", "Skagerrak Fm. Top", "Smith Bank Fm. Top"]\n'
    F3_SRC = Path(os.environ.get("PHASE1_F3_SRC", "/tmp/f3_src")); F3_SRC.mkdir(parents=True, exist_ok=True)
    F3W = Path(os.environ.get("PHASE1_F3_WORK", "/tmp/f3_work")); F3W.mkdir(parents=True, exist_ok=True)
    for name, (fid, size) in F3_FILES.items():
        dst = F3_SRC / name
        if dst.exists() and dst.stat().st_size == size:
            continue
        url = f"https://data.mendeley.com/public-files/datasets/gnvyh3msrj/files/{fid}/file_downloaded"
        print(f"downloading {name} ({size / 1e6:.0f} MB) ...", flush=True)
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=120) as r, open(dst, "wb") as fo:
            shutil.copyfileobj(r, fo, 16 << 20)
        if dst.stat().st_size != size:
            raise RuntimeError(f"{name}: got {dst.stat().st_size} bytes, expected {size}")
    if not (F3W / "f3_labels.npy").exists():
        for kind, dt in (("seismic", np.float32), ("labels", np.uint8)):
            v = np.zeros((601, 901, 255), dt)   # test1 precedes train in inline; test2 continues in crossline
            v[:200, :701] = np.load(F3_SRC / f"F3_test1_{kind}.npy")
            v[200:, :701] = np.load(F3_SRC / f"F3_train_{kind}.npy")
            v[:, 701:] = np.load(F3_SRC / f"F3_test2_{kind}.npy")
            np.save(F3W / f"f3_{kind}.npy", v); del v
    (F3W / "f3.toml").write_text(F3_TOML)
    SEIS, LABS, CFG_PATH = F3W / "f3_seismic.npy", F3W / "f3_labels.npy", F3W / "f3.toml"
    if not (F3W / "audit" / "split.json").exists():
        r = subprocess.run([sys.executable, str(CODE / "parihaka_audit.py"), "--seismic", str(SEIS), "--labels", str(LABS),
                            "--config", str(CFG_PATH), "--out", str(F3W / "audit")], capture_output=True, text=True)
        if r.returncode: print(r.stdout[-2000:], r.stderr[-3000:]); raise RuntimeError("F3 audit failed")
    SPLIT_PATH, LIN_PATH = F3W / "audit" / "split.json", F3W / "audit" / "lineament_map.npy"
    got = json.loads(SPLIT_PATH.read_text()).get("hash")
    if got != F3_SPLIT_HASH: raise RuntimeError(f"F3 split hash {got} != {F3_SPLIT_HASH}")
    WELLS_DIR = F3W / "wells"; WELLS_DIR.mkdir(exist_ok=True)
    for wname, want in F3_WELLS.items():
        n, f = wname.split("_")[1][1:], wname.split("_")[2][1:].split(".")[0]
        wp = WELLS_DIR / wname
        if not wp.exists():
            r = subprocess.run([sys.executable, str(CODE / "wells.py"), "--labels", str(LABS), "--config", str(CFG_PATH),
                                "--split", str(SPLIT_PATH), "--fold", f, "--n", n, "--mode", "random", "--out", str(wp)],
                               capture_output=True, text=True)
            if r.returncode: print(r.stderr[-3000:]); raise RuntimeError("F3 wells failed")
        d = np.load(wp); h = hashlib.md5()
        for k in sorted(d.files): h.update(k.encode()); h.update(np.ascontiguousarray(d[k]).tobytes())
        if h.hexdigest()[:12] != want: raise RuntimeError(f"{wname}: content hash {h.hexdigest()[:12]} != {want}")
    print("F3 rebuilt: split hash", got, "| 16 well sets match the local run")
print("code:", CODE); print("seismic:", SEIS); print("labels:", LABS)

import tomllib
from parihaka_audit import load_array, to_il_xl_z
from wells import fold_masks
from scoring import reservoir_lut
from baseline_ik import correlated_uniform, ok_weights, ok_variance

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
s = np.array(seis_full[:, :, zp0:zp1], np.float32); del seis_full  # copy: input may be a read-only float32 memmap
s /= s.std() + 1e-9; np.clip(s, -5, 5, out=s)
seis = np.zeros((n_il, n_xl, L), np.float16); seis[:, :, :zp1 - zp0] = s; del s
zchan = np.linspace(0, 1, L, dtype=np.float32)
res_col = np.isin(target, res_classes).any(-1)   # columns with any reservoir (to oversample them in training)

def pick_val_blocks(vfold):
    """Validation blocks from fold f+1 (never the test fold)."""
    bl = [b for b in split["blocks"] if b["fold"] == vfold]
    if VAL_RULE == "fold":
        return bl
    return sorted(bl, key=lambda b: -res_col[b["il0"]:b["il1"], b["xl0"]:b["xl1"]].mean())[:2]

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

CIN = 6 if CONDITION_ON_WELLS else 2
COND_SETS = {}   # well tag -> maps, when WELL_MATCHED
COND = None   # (il, xl, 4): kriged thickness mean and std, kriged reservoir centre (network depth index) and std; per fold
zidx = np.arange(L, dtype=np.float32)

def to_input(sp, cp=None):  # (B, il, xl, L) seismic [+ (B, il, xl, 3) maps] -> (B, CIN, il, xl, L) tensor
    b = torch.from_numpy(sp.astype(np.float32))
    z = torch.from_numpy(zchan).view(1, 1, 1, -1).expand_as(b)
    ch = [b, z]
    if CONDITION_ON_WELLS:
        c = torch.from_numpy(np.ascontiguousarray(cp, dtype=np.float32))
        ch += [(c[..., 0:1] / 40).expand_as(b), (c[..., 1:2] / 40).expand_as(b),
               ((torch.from_numpy(zidx).view(1, 1, 1, -1) - c[..., 2:3]) / 20).clamp(-5, 5).expand_as(b),
               (c[..., 3:4] / 20).expand_as(b)]
    return torch.stack(ch, 1).to(DEV)

def prior_logits(cp):
    """Class logits whose softmax gives the kriged prior: P(reservoir) = P(thickness > 2 |z - centre|) with
    thickness ~ N(mean, std) and the centre's own uncertainty; the other classes share the rest equally."""
    c = torch.from_numpy(np.ascontiguousarray(cp, dtype=np.float32)).to(DEV)
    z = torch.from_numpy(zidx).to(DEV).view(1, 1, 1, -1)
    tm, ts, zm, zs = c[..., 0:1], c[..., 1:2], c[..., 2:3], c[..., 3:4]
    d = (z - zm).abs() + 0.5
    p0 = (1 - torch.special.ndtr((2 * d - tm) / torch.sqrt(ts ** 2 + 4 * zs ** 2 + 1.0))).clamp(1e-4, 1 - 1e-4)
    out = torch.log((1 - p0) / max(K - len(res_classes), 1)).unsqueeze(1).repeat(1, K, 1, 1, 1)
    out[:, res_classes] = (torch.log(p0) - np.log(len(res_classes))).unsqueeze(1)
    return out

def logits_of(net, sp, cp):
    lg = net(to_input(sp, cp)).float()
    return lg + prior_logits(cp) if RESIDUAL_PRIOR else lg
def cond_maps(fold, allowed=None, wells_path=None):
    """Kriged maps from the fold's pseudo-wells (COND_WELLS of them, or the file given). Each block's values come from the wells outside that
    block and its buffer, so training blocks see well information at the same distances as the test blocks."""
    W = np.load(wells_path or WELLS_DIR / f"wells_n{COND_WELLS}_f{fold}.npz")
    il, xl = W["il"], W["xl"]; ind = lut[W["facies"][:, z0:z1].astype(np.int64)]
    if allowed is not None:   # data budget: only wells inside the allowed (labelled) area
        k = allowed[il, xl]; il, xl, ind = il[k], xl[k], ind[k]
    t = ind.sum(1).astype(float); has = t > 0
    zc = np.array([np.nonzero(r)[0].mean() if r.any() else np.nan for r in ind]) + off
    xy = np.column_stack([il, xl]).astype(float); buf = int(split["buffer_traces"])
    M = np.zeros((n_il, n_xl, 4), np.float32)
    for b in split["blocks"]:
        near = (il >= b["il0"] - buf) & (il < b["il1"] + buf) & (xl >= b["xl0"] - buf) & (xl < b["xl1"] + buf)
        ii, xx = np.meshgrid(np.arange(b["il0"], b["il1"]), np.arange(b["xl0"], b["xl1"]), indexing="ij")
        tg = np.column_stack([ii.ravel(), xx.ravel()]).astype(float)
        s1, s2 = ~near, ~near & has
        tm = np.clip(ok_weights(xy[s1], tg, COND_RANGE, COND_NUGGET) @ t[s1], 0, None)
        ts = np.sqrt(ok_variance(xy[s1], tg, COND_RANGE, COND_NUGGET, float(t[s1].var())))
        if s2.sum() >= 2:
            zm = ok_weights(xy[s2], tg, COND_RANGE, COND_NUGGET) @ zc[s2]
            zs = np.sqrt(ok_variance(xy[s2], tg, COND_RANGE, COND_NUGGET, float(zc[s2].var())))
        else:
            zm, zs = np.full(len(tg), L / 2), np.full(len(tg), L / 4)
        M[b["il0"]:b["il1"], b["xl0"]:b["xl1"]] = np.stack([tm, ts, zm, zs], -1).reshape(ii.shape + (4,))
    return M

# %%
# ---------------------------------------------------------------- patches, training, prediction
def column_pool(mask2d):
    i, x = np.nonzero(mask2d); return np.column_stack([i, x])

def sample_patches(rng, n, cols_any, cols_res, allowed, P, augment=True):
    xs, ys, cs = [], [], []
    for _ in range(n):
        pool = cols_res if (len(cols_res) and rng.random() < 0.5) else cols_any
        ci, cx = pool[rng.integers(len(pool))]
        i0 = int(np.clip(ci - P // 2, 0, n_il - P)); x0 = int(np.clip(cx - P // 2, 0, n_xl - P))
        sp = seis[i0:i0 + P, x0:x0 + P].astype(np.float32)
        tp = target[i0:i0 + P, x0:x0 + P].copy()
        tp[~allowed[i0:i0 + P, x0:x0 + P]] = 255          # loss only where labels may be used
        CM = COND_SETS[list(COND_SETS)[rng.integers(len(COND_SETS))]] if WELL_MATCHED else COND
        cp = CM[i0:i0 + P, x0:x0 + P] if CONDITION_ON_WELLS else np.zeros((P, P, 0), np.float32)
        if augment:
            if rng.random() < 0.5: sp, tp, cp = sp[::-1], tp[::-1], cp[::-1]
            if rng.random() < 0.5: sp, tp, cp = sp[:, ::-1], tp[:, ::-1], cp[:, ::-1]
            sp = sp * rng.uniform(0.8, 1.25)
        xs.append(np.ascontiguousarray(sp)); ys.append(np.ascontiguousarray(tp)); cs.append(np.ascontiguousarray(cp))
    return np.stack(xs), np.stack(ys), np.stack(cs)

def val_loss(net, vx, vy, vc):
    net.eval(); tot = n = 0.0
    with torch.no_grad(), torch.autocast(DEV, enabled=AMP):
        for k in range(0, len(vx), BATCH):
            lg = logits_of(net, vx[k:k + BATCH], vc[k:k + BATCH])
            y = torch.from_numpy(vy[k:k + BATCH].astype(np.int64)).to(DEV)
            m = (y != 255).sum().item()
            if m:
                tot += F.cross_entropy(lg, y, ignore_index=255, reduction="sum").item(); n += m
    net.train(); return tot / max(n, 1)

def train_member(fold, member, train_ok, val_cols_mask, log):
    rng = np.random.default_rng([SEED, fold, member]); torch.manual_seed(SEED + 100 * fold + member)
    cols_any, cols_res = column_pool(train_ok), column_pool(train_ok & res_col)
    v_any, v_res = column_pool(val_cols_mask), column_pool(val_cols_mask & res_col)
    vx, vy, vc = sample_patches(np.random.default_rng([SEED, fold, 999]), N_VAL_PATCH, v_any, v_res, val_cols_mask, PATCH, False)
    net = UNet3D(CIN, K, BASE_CH).to(DEV)
    if RESIDUAL_PRIOR:   # start exactly at the prior; training learns the corrections
        nn.init.zeros_(net.head.weight); nn.init.zeros_(net.head.bias)
    opt = torch.optim.AdamW(net.parameters(), lr=LR, weight_decay=1e-4)
    sched = torch.optim.lr_scheduler.OneCycleLR(opt, max_lr=LR, total_steps=STEPS, pct_start=0.1)
    scaler = torch.amp.GradScaler(enabled=AMP)
    t0 = time.time()
    best = val_loss(net, vx, vy, vc)   # step 0 is a candidate too: with the prior, "no correction" can win
    best_state = {k: v.detach().cpu().clone() for k, v in net.state_dict().items()}
    print(f"fold {fold} member {member} step 0: val {best:.4f}")
    for step in range(1, STEPS + 1):
        xb, yb, cb = sample_patches(rng, BATCH, cols_any, cols_res, train_ok, PATCH)
        with torch.autocast(DEV, enabled=AMP):
            loss = F.cross_entropy(logits_of(net, xb, cb), torch.from_numpy(yb.astype(np.int64)).to(DEV), ignore_index=255)
        opt.zero_grad(set_to_none=True); scaler.scale(loss).backward(); scaler.step(opt); scaler.update(); sched.step()
        if step % VAL_EVERY == 0 or step == STEPS:
            vl = val_loss(net, vx, vy, vc)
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
                sp0 = seis[i0:i0 + P, x0:x0 + P][None]
                cp0 = COND[i0:i0 + P, x0:x0 + P][None] if CONDITION_ON_WELLS else None
                flips = [(False, False), (True, False), (False, True), (True, True)] if TTA else [(False, False)]
                pr = 0
                for fi, fx in flips:
                    sl = (slice(None), slice(None, None, -1) if fi else slice(None), slice(None, None, -1) if fx else slice(None))
                    sp = np.ascontiguousarray(sp0[sl]); cp = np.ascontiguousarray(cp0[sl]) if cp0 is not None else None
                    q = torch.softmax(logits_of(net, sp, cp), 1)[0, res_classes].sum(0).cpu().numpy()
                    pr = pr + q[(sl[1], sl[2])] / len(flips)
                sp = sp0
                ww = w2[:sp.shape[1], :sp.shape[2]]
                acc[i0:i0 + P, x0:x0 + P] += pr * ww; wsum[i0:i0 + P, x0:x0 + P] += ww
    net.train()
    return (acc / wsum)[:, :, off:off + (z1 - z0)]

def fit_shift(p, y, penalty=0.02):
    """Intercept-only recalibration: p' = sigmoid(logit(p) + b), b pulled weakly towards 0. One parameter,
    because a validation set of ~100 candidates cannot support a slope as well (a 2-parameter fit overfitted)."""
    from scipy.optimize import minimize_scalar
    x = np.log(np.clip(p, 1e-6, 1 - 1e-6) / np.clip(1 - p, 1e-6, 1)).astype(np.float64)
    f = lambda b: np.mean(np.logaddexp(0, x + b) - y * (x + b)) + penalty * b * b
    return float(minimize_scalar(f, bounds=(-4, 4), method="bounded").x)

def fit_platt(p, y):
    """p' = sigmoid(a * logit(p) + b), fitted by bounded L-BFGS with a weak pull towards (1, 0).
    Bounded so that a validation sample with almost no reservoir cannot push it to extremes."""
    from scipy.optimize import minimize
    x = np.log(np.clip(p, 1e-6, 1 - 1e-6) / np.clip(1 - p, 1e-6, 1)).astype(np.float64)
    def f(w):
        z = w[0] * x + w[1]; g = 1 / (1 + np.exp(-np.clip(z, -30, 30))) - y
        nll = np.mean(np.logaddexp(0, z) - y * z) + 1e-3 * ((w[0] - 1) ** 2 + w[1] ** 2)
        return nll, np.array([np.mean(g * x) + 2e-3 * (w[0] - 1), np.mean(g) + 2e-3 * w[1]])
    r = minimize(f, [1.0, 0.0], jac=True, method="L-BFGS-B", bounds=[(0.05, 5.0), (-10.0, 10.0)])
    return float(r.x[0]), float(r.x[1])

def apply_platt(p, a, b):
    x = np.log(np.clip(p, 1e-6, 1 - 1e-6) / np.clip(1 - p, 1e-6, 1))
    return (1 / (1 + np.exp(-(a * x + b)))).astype(np.float32)

# %%
# ---------------------------------------------------------------- run the folds
def well_sets(fold):
    ws = {p.stem.split("_")[1]: p for p in sorted(WELLS_DIR.glob(f"wells_n*_f{fold}.npz"))}
    return {k: v for k, v in ws.items() if SCORE_TAGS is None or k in SCORE_TAGS}

def run_scoring(fold, tag, wells_path, cache):
    cmd = [sys.executable, str(CODE / "scoring.py"), "--labels", str(LABS), "--config", str(CFG_PATH),
           "--split", str(SPLIT_PATH), "--fold", str(fold), "--wells", str(wells_path), "--lineament", str(LIN_PATH),
           "--realizations", str(TMP), "--window-only", "--name", NAME, "--model-cache", str(cache),
           "--out", str(OUT / "scores" / f"{NAME}_{tag}_f{fold}")]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stdout[-2000:], r.stderr[-4000:]); raise RuntimeError("scoring failed")

def run_folds():
    """Train, predict, calibrate, simulate and score every fold in FOLDS with the current globals."""
    global COND
    (OUT / "models").mkdir(exist_ok=True)
    log = open(OUT / "train_log.txt", "a")
    for fold in FOLDS:
        done = [OUT / "scores" / f"{NAME}_{tag}_f{fold}" / "scores.json" for tag in well_sets(fold)]
        if done and all(d.exists() for d in done):
            print(f"fold {fold}: already scored, skipping"); continue
        vfold = (fold + 1) % split.get("n_folds", 4)
        test, keep_test = fold_masks(split, fold, (n_il, n_xl))
        vblocks = pick_val_blocks(vfold)
        vtest = np.zeros((n_il, n_xl), bool)
        for b in vblocks:
            vtest[b["il0"]:b["il1"], b["xl0"]:b["xl1"]] = True
        buf = int(split["buffer_traces"])
        keep_val = ~ndimage.maximum_filter(vtest, size=2 * buf + 1, mode="constant")
        train_ok = keep_test & keep_val
        allowed = None
        if TRAIN_FRAC < 1.0:   # data scaling: keep a nested, seeded subset of the training blocks
            tb = [b for b in split["blocks"] if b["fold"] not in (fold, vfold)]
            order_b = np.random.default_rng([SEED, fold, 555]).permutation(len(tb))
            sub = np.zeros((n_il, n_xl), bool)
            for q in order_b[:max(1, int(round(TRAIN_FRAC * len(tb))))]:
                b = tb[q]; sub[b["il0"]:b["il1"], b["xl0"]:b["xl1"]] = True
            train_ok = train_ok & sub
            allowed = sub | vtest
        print(f"\n=== fold {fold}: training labels on {train_ok.mean():.0%} of the survey; validation blocks "
              f"{[b['block'] for b in vblocks]} (fold {vfold})")
        if CONDITION_ON_WELLS:
            t1 = time.time()
            if WELL_MATCHED:
                COND_SETS.clear(); COND_SETS.update({t: cond_maps(fold, allowed, wp) for t, wp in well_sets(fold).items()})
            else:
                COND = cond_maps(fold, allowed)
            print(f"kriged well maps for fold {fold} in {time.time() - t1:.0f} s")
        states, calib = [], []
        for m in range(N_MEMBERS):
            ck = OUT / "models" / f"{NAME}_f{fold}_m{m}_s{STEPS}.pt"
            if ck.exists():
                states.append((torch.load(ck, map_location="cpu"), float("nan"))); print("loaded", ck.name)
            else:
                net, best = train_member(fold, m, train_ok, vtest & keep_test, log)
                torch.save(net.state_dict(), ck); states.append(({k: v.cpu() for k, v in net.state_dict().items()}, best)); del net
        # one pass per well set when WELL_MATCHED (maps from that set, scored only against it), else a single pass
        for etag in (list(COND_SETS) if WELL_MATCHED else [None]):
            if WELL_MATCHED:
                COND = COND_SETS[etag]; print(f"--- fold {fold}: predicting with the {etag} well maps")
            sfx = f"_{etag}" if etag else ""
            Ps = []
            for m, (state, best) in enumerate(states):
                net = UNet3D(CIN, K, BASE_CH).to(DEV); net.load_state_dict(state)
                P = predict_reservoir(net); del net
                if AMP: torch.cuda.empty_cache()
                # calibrate on the validation blocks (never the test blocks)
                vi, vx = np.nonzero(vtest & keep_test)
                rs = np.random.default_rng([SEED, fold, m, 7]); k = rs.choice(len(vi), min(len(vi), 20000), replace=False)
                pa, pb = fit_platt(P[vi[k], vx[k]].ravel(), res_window[vi[k], vx[k]].ravel().astype(float))
                if pa in (0.05, 5.0) or abs(pb) == 10.0:
                    print(f"  WARNING member {m}: calibration hit its bounds (a={pa:.2f}, b={pb:.2f}); check this member")
                Ps.append(apply_platt(P, pa, pb)); calib.append({"member": m, "well_set": etag, "val_ce": best, "platt_a": pa, "platt_b": pb})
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
            np.savez_compressed(OUT / f"prob_test_f{fold}{sfx}.npz", il=ti.astype(np.int16), xl=tx.astype(np.int16),
                                p=Pmean[ti, tx].astype(np.float16), window=np.array([z0, z1]))
            del Ps, Pmean
            cache = OUT / "cache" / f"{NAME}_f{fold}{sfx}.npz"
            if CAND_CALIB:
                # P(success) on the validation blocks' candidates from the same realizations -> Platt fit -> applied to the
                # test candidates. Written as scoring.py's model cache, so scoring uses the recalibrated values.
                from scoring import success_counts
                spc = dec["candidate_spacing_traces"]; lat = np.zeros((n_il, n_xl), bool); lat[spc // 2::spc, spc // 2::spc] = True
                ci, cx = np.nonzero(lat & test); vci, vcx = np.nonzero(lat & vtest & keep_test)
                Hh, Aa = dec["net_thickness_samples"], dec["min_footprint_traces"]
                yv = (success_counts(res_window, Hh, Aa)[vci, vcx] >= Hh).astype(float)
                hit_t, hit_v, vols = np.zeros(ci.size), np.zeros(vci.size), []
                mres = np.zeros(res_window.shape, np.float32)
                btest = [b for b in split["blocks"] if b["fold"] == fold]
                files = sorted(TMP.glob("real_*.npy"))
                for f in files:
                    r = np.load(f) > 0; sc = success_counts(r, Hh, Aa)
                    hit_t += sc[ci, cx] >= Hh; hit_v += sc[vci, vcx] >= Hh; mres += r
                    vols.append([sc[b["il0"]:b["il1"], b["xl0"]:b["xl1"]].mean() for b in btest])
                pt, pv = hit_t / len(files), hit_v / len(files); mres /= len(files)
                ca, cb2 = (1.0, fit_shift(np.clip(pv, 0.02, 0.98), yv)) if vci.size >= 40 else (1.0, 0.0)
                calib.append({"candidate_level": True, "well_set": etag, "platt_a": ca, "platt_b": cb2, "n_val_candidates": int(vci.size),
                              "val_base_rate": float(yv.mean()), "val_brier_before": float(((pv - yv) ** 2).mean()),
                              "val_brier_after": float(((apply_platt(np.clip(pv, 0.02, 0.98), ca, cb2) - yv) ** 2).mean())})
                print(f"validation success rate {yv.mean():.2f}; candidate calibration on {vci.size} validation candidates: a={ca:.2f} b={cb2:.2f}, val Brier "
                      f"{calib[-1]['val_brier_before']:.3f} -> {calib[-1]['val_brier_after']:.3f}")
                cache.parent.mkdir(parents=True, exist_ok=True)
                np.savez(cache, ci=ci, cx=cx, p_model=apply_platt(np.clip(pt, 0.02, 0.98), ca, cb2), mean_res=mres.astype(np.float16),
                         method=f"realizations (n={len(files)}), recalibrated on validation candidates (Platt a={ca:.2f}, b={cb2:.2f})",
                         vol_real=np.array(vols))
                del mres
            for tag, wp in well_sets(fold).items():
                if WELL_MATCHED and tag != etag: continue
                run_scoring(fold, tag, wp, cache)
                sj = json.loads((OUT / "scores" / f"{NAME}_{tag}_f{fold}" / "scores.json").read_text())["results"][NAME]
                print(f"fold {fold} [{tag} wells]: Brier {sj['brier']:.3f}  AUC {sj['auc']:.3f}  top-20% {sj['top20pct_hit_rate']:.2f}")
            shutil.rmtree(TMP, ignore_errors=True)
        (OUT / f"calibration_f{fold}.json").write_text(json.dumps(calib, indent=2))
    log.close()
    shutil.rmtree(OUT / "cache", ignore_errors=True)   # big; re-creatable from the saved models

if SCALING_GRID is None:
    run_folds()
else:
    BASE_NAME, BASE_MEMBERS = NAME, N_MEMBERS
    for TRAIN_FRAC, STEPS in SCALING_GRID:
        N_MEMBERS = 1
        NAME = f"{BASE_NAME}_d{int(round(TRAIN_FRAC * 100))}_s{STEPS}"
        OUT = WORK / f"{BASE_NAME}_scaling" / NAME; OUT.mkdir(parents=True, exist_ok=True)
        print(f"\n##### scaling point {NAME}: {TRAIN_FRAC:.0%} of the training blocks, {STEPS} steps, 1 member")
        run_folds()
    NAME, OUT, N_MEMBERS, TRAIN_FRAC = BASE_NAME, WORK / f"{BASE_NAME}_scaling", BASE_MEMBERS, 1.0

# %%
# ---------------------------------------------------------------- pool and compare with the baselines
def pool(tag, ref_model, ref_dir_glob, out_name):
    runs = [str(OUT / "scores" / f"{NAME}_{tag}_f{f}") for f in FOLDS]
    refs = [p for f in FOLDS for p in glob.glob(str(BUNDLE / "bench" / f"{ref_dir_glob}_f{f}"))]
    cmd = [sys.executable, str(CODE / "pool_scores.py"), "--runs", *runs, "--model", NAME, "--out", str(OUT / out_name)]
    if len(refs) == len(runs):
        cmd += ["--ref-runs", *refs, "--ref-model", ref_model]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-3000:]); return None
    return json.loads((OUT / out_name / "pooled.json").read_text())

rows = []
for tag in sorted({p.name.split("_")[1] for p in (OUT / "scores").glob(f"{NAME}_*")}, key=lambda t: int(t[1:])):
    for ref_model, ref_glob in [("ik_mapblk", f"mapblk_{tag}"), ("ik_map", f"map_{tag}"), ("ik_mapseisblk", f"mapseisblk_{tag}")]:
        d = pool(tag, ref_model, ref_glob, f"pooled_{NAME}_{tag}_vs_{ref_model}")
        if d is None or "paired_vs_reference" not in d: continue
        pv, u, rf = d["paired_vs_reference"], d["results"][NAME], d["paired_vs_reference"]["reference_scores"]
        rows.append([f"{tag[1:]} wells", ref_model, u["auc"], rf["auc"], u["brier"], rf["brier"],
                     pv["delta_brier"], pv["delta_brier_ci95"], pv["delta_regret_per_candidate"], pv["delta_regret_ci95"]])

print(f"\nU-Net ensemble vs baselines, folds {FOLDS} (Δ < 0 = U-Net better)")
print(f"{'conditioning':>13} {'reference':>11} {'AUC '+NAME:>9} {'AUC ref':>8} {'Brier '+NAME:>11} {'Brier ref':>10} {'Δ Brier [95% CI]':>26} {'Δ regret [95% CI]':>26}")
for r in rows:
    print(f"{r[0]:>13} {r[1]:>11} {r[2]:9.3f} {r[3]:8.3f} {r[4]:11.3f} {r[5]:10.3f} "
          f"{r[6]:+8.4f} [{r[7][0]:+.4f}, {r[7][1]:+.4f}] {r[8]:+8.4f} [{r[9][0]:+.4f}, {r[9][1]:+.4f}]")
(OUT / "summary.json").write_text(json.dumps({"folds": FOLDS, "settings": {k: globals()[k] for k in
    ["N_MEMBERS", "STEPS", "BATCH", "PATCH", "BASE_CH", "LR", "R_PER_MEMBER", "PFIELD_SIGMA", "SEED"]},
    "rows": rows, "flags": {"CONDITION_ON_WELLS": CONDITION_ON_WELLS, "RESIDUAL_PRIOR": RESIDUAL_PRIOR, "TTA": TTA, "VAL_RULE": VAL_RULE,
                            "CAND_CALIB": CAND_CALIB, "COND_WELLS": COND_WELLS, "WELL_MATCHED": WELL_MATCHED}}, indent=2, default=float))
print("\nEach row's U-Net predictions use the maps from that row's well set (like-for-like)." if WELL_MATCHED else
      "\nThe U-Net is the same model whatever the well set: the rows differ in the baseline it is paired with and in "
      "the distance/lineament covariates. ik_mapblk with 300 wells is the information-matched, strongest comparison.")

# %%
# ---------------------------------------------------------------- package the outputs
shutil.make_archive(str(WORK / f"{NAME}_out"), "zip", OUT)
print("done ->", WORK / f"{NAME}_out.zip", f"({(WORK / f'{NAME}_out.zip').stat().st_size / 1e6:.0f} MB)")
# compact copy of the per-candidate predictions (lets the results be rebuilt elsewhere if files are lost)
import csv as _csv
_c = {p.parent.name: [[r["il"], r["xl"], round(float(r[NAME]), 4)] for r in _csv.DictReader(open(p))]
      for p in sorted((OUT / "scores").glob(f"{NAME}_{'n*' if WELL_MATCHED else 'n15'}_f*/candidates.csv"))}
print("CANDS_JSON=" + json.dumps(_c))
if SCALING_GRID is not None:   # one compact line per scaling point (predictions for every fold, 15-well covariates)
    for d in sorted(p for p in OUT.iterdir() if p.is_dir()):
        _s = {q.parent.name: [round(float(r[d.name]), 4) for r in _csv.DictReader(open(q))]
              for q in sorted((d / "scores").glob(f"{d.name}_n15_f*/candidates.csv"))}
        print("SCALE_JSON " + d.name + "=" + json.dumps(_s))
