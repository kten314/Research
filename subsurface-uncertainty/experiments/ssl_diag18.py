#!/usr/bin/env python3
"""REGISTRY #18 diagnostic (not a criterion): how much per-trace net thickness each attribute set explains out of block.
Gradient boosting (ml_drift.train) on the training folds' dense labels, leave-blocks-out R^2, per fold.
Usage: python experiments/ssl_diag18.py DATASET(parihaka|f3) NAME=ATTR_DIR [NAME=ATTR_DIR ...]
"""
import json, sys, tomllib
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT))
from parihaka_audit import load_array, to_il_xl_z  # noqa: E402
from scoring import reservoir_lut  # noqa: E402
import ml_drift  # noqa: E402

DS = {"parihaka": ("/mnt/user-data/uploads/phase1/data/parihaka_full/parihaka_labels_train.npz", ROOT / "phase1.toml", "/tmp/apf_h20/split.json"),
      "f3": ("/tmp/f3/f3_labels.npy", "/tmp/f3/f3.toml", "/tmp/f3/audit/split.json")}
ds = sys.argv[1]; lab_p, cfg_p, split_p = DS[ds]
cfg = tomllib.loads(Path(cfg_p).read_text()); dec = cfg["decision"]
labels = to_il_xl_z(load_array(lab_p), cfg["parihaka"]["axis_order"], [])
z0, z1 = dec["eval_window_samples"]; z1 = labels.shape[2] if z1 == -1 else min(z1, labels.shape[2])
t_true = reservoir_lut(cfg, labels)[np.asarray(labels[:, :, z0:z1]).astype(np.int64)].sum(-1).astype(float); del labels
split = json.loads(Path(split_p).read_text())
out = {}
for arg in sys.argv[2:]:
    name, adir = arg.split("=", 1)
    ml_drift.ATTRS = sorted(q.stem for q in Path(adir).glob("*.npy"))   # every map in the folder
    r2 = [ml_drift.train(adir, t_true, split, f, seed=0)[1]["train_r2_out_of_block"] for f in range(4)]
    out[name] = r2; print(f"{ds} {name}: out-of-block R^2 by fold {np.round(r2, 3).tolist()}, mean {np.mean(r2):.3f}", flush=True)
json.dump(out, open(f"/tmp/ssl_diag18_{ds}.json", "w"), indent=1)
