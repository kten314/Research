#!/usr/bin/env python3
"""REGISTRY #19 label-free realism check: can a classifier tell synthetic traces from real ones, on the 64 features?
AUC 0.5 = indistinguishable. Real reference = full-survey features of both surveys; 'crop' = untouched real crops
featurized like the synthetic surveys (separates crop-edge effects from realism).
Usage: python experiments/coverage19.py DIR [DIR ...]      (DIR holds pure_*.npz / planted_*.npz / crop_*.npz)
"""
import glob, sys
from pathlib import Path
import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.model_selection import cross_val_score

rng = np.random.default_rng(0)
real = np.concatenate([np.load(f"/tmp/sim3/real_{n}_feat64.npy").reshape(-1, 64)[rng.choice(400000, 15000, replace=False) if n == "parihaka" else
                       rng.choice(541501, 15000, replace=False)] for n in ["parihaka", "f3"]]).astype(np.float32)
for d in sys.argv[1:]:
    for kind in ["crop", "pure", "planted"]:
        fs = sorted(glob.glob(f"{d}/{kind}_*.npz"))
        if not fs:
            continue
        syn = np.concatenate([np.load(f)["feat"].reshape(-1, 64)[rng.choice(128 * 128, 30000 // len(fs), replace=False)] for f in fs]).astype(np.float32)
        X = np.concatenate([real, syn]); y = np.r_[np.zeros(len(real)), np.ones(len(syn))]
        auc = cross_val_score(HistGradientBoostingClassifier(max_iter=200, random_state=0), X, y, cv=5, scoring="roc_auc").mean()
        mean_gap = np.abs(syn.mean(0) - real.mean(0)).max(); sd_ratio = (syn.std(0) / real.std(0))
        print(f"{Path(d).name} {kind:8s} n={len(fs):3d}  real-vs-synthetic AUC {auc:.3f}   max |mean gap| {mean_gap:.2f} sd   sd ratio {sd_ratio.min():.2f}-{sd_ratio.max():.2f}", flush=True)
