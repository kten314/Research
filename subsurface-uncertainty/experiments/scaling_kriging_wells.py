"""Pseudo-wells for the data-scaling comparison: every column on a regular grid (spacing traces) inside the
labelled area a U-Net scaling point may use (a nested, seeded subset of the training blocks, plus the
validation fold), outside the test fold and its buffer. Same subset rule as unet_ensemble.py (TRAIN_FRAC).

    python experiments/scaling_kriging_wells.py --labels L --config phase1.toml --split split.json \
        --fold 0 --frac 0.5 --spacing 20 --out wells.npz
"""
import argparse, json, sys, tomllib
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from parihaka_audit import load_array, to_il_xl_z
from wells import fold_masks

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("--labels", required=True); ap.add_argument("--config", required=True); ap.add_argument("--split", required=True)
ap.add_argument("--fold", type=int, required=True); ap.add_argument("--frac", type=float, required=True)
ap.add_argument("--spacing", type=int, default=20); ap.add_argument("--seed", type=int, default=20261124)
ap.add_argument("--out", required=True)
a = ap.parse_args()
cfg = tomllib.loads(Path(a.config).read_text())
lab = to_il_xl_z(load_array(a.labels), cfg["parihaka"]["axis_order"], [])
n_il, n_xl, _ = lab.shape
split = json.loads(Path(a.split).read_text())
vfold = (a.fold + 1) % split.get("n_folds", 4)
test, keep_test = fold_masks(split, a.fold, (n_il, n_xl))
tb = [b for b in split["blocks"] if b["fold"] not in (a.fold, vfold)]
order_b = np.random.default_rng([a.seed, a.fold, 555]).permutation(len(tb))
allowed = np.zeros((n_il, n_xl), bool)
for q in order_b[:max(1, int(round(a.frac * len(tb))))]:
    b = tb[q]; allowed[b["il0"]:b["il1"], b["xl0"]:b["xl1"]] = True
for b in split["blocks"]:
    if b["fold"] == vfold:
        allowed[b["il0"]:b["il1"], b["xl0"]:b["xl1"]] = True
allowed &= keep_test
grid = np.zeros((n_il, n_xl), bool); grid[a.spacing // 2::a.spacing, a.spacing // 2::a.spacing] = True
wi, wx = np.nonzero(grid & allowed)
np.savez_compressed(a.out, il=wi.astype(np.int32), xl=wx.astype(np.int32),
                    facies=np.stack([np.asarray(lab[i, j, :]) for i, j in zip(wi, wx)]).astype(np.int8),
                    fold=a.fold, mode=f"grid{a.spacing}_frac{a.frac}", seed=a.seed)
print(f"[scaling wells] fold {a.fold} frac {a.frac}: {wi.size} wells on a {a.spacing}-trace grid -> {a.out}")
