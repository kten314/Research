#!/usr/bin/env python3
"""REGISTRY #24 D1: dense well sets for the Parihaka benchmark (every STEP-th inline/crossline of the fold's training area).
Same file format as the benchmark's wells_n*_f*.npz. Usage: python experiments/diag24_dense_wells.py OUTDIR [STEP]"""
import json, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT))
from parihaka_audit import load_array, to_il_xl_z  # noqa: E402
from wells import fold_masks  # noqa: E402
import tomllib  # noqa: E402

out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); step = int(sys.argv[2]) if len(sys.argv) > 2 else 12
cfg = tomllib.loads((ROOT / "phase1.toml").read_text()); split = json.loads(Path("/tmp/apf_h20/split.json").read_text())
lab = to_il_xl_z(load_array("/mnt/user-data/uploads/phase1/data/parihaka_full/parihaka_labels_train.npz"), cfg["parihaka"]["axis_order"], [])
ref = np.load("/tmp/ikpar_map/wells_n300_f0.npz")
for f in range(4):
    _, train = fold_masks(split, f, lab.shape[:2])
    g = np.zeros_like(train); g[step // 2::step, step // 2::step] = True
    il, xl = np.nonzero(g & train)
    np.savez(out / f"wells_dense_f{f}.npz", il=il.astype(np.int32), xl=xl.astype(np.int32), facies=lab[il, xl, :].astype(np.int8),
             fold=np.int64(f), mode=np.str_("dense"), seed=np.int64(0), window=ref["window"])
    print("fold", f, len(il), "wells")
