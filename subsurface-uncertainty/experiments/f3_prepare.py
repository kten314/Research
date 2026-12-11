"""Assemble the F3 Netherlands facies benchmark into one volume and check the second-dataset rules (REGISTRY).

usage: python experiments/f3_prepare.py DATA_DIR OUT_DIR
DATA_DIR holds F3_{train,test1,test2}_{seismic,labels}.npy (Mendeley redistribution of Zenodo 3755060).
Writes OUT_DIR/f3_seismic.npy, f3_labels.npy (inline, crossline, time; 601 x 901 x 255) and f3_rules.json.
The lineament map comes from parihaka_audit.py (run separately on the assembled volume).
"""
import json, sys
from pathlib import Path
import numpy as np

EXPECT = {"train": (401, 701, 255), "test1": (200, 701, 255), "test2": (601, 200, 255)}
# Zenodo's listed sizes (bytes, rounded to 0.1 MB) for the same arrays
ZENODO_MB = {"train_seismic": 573.4, "train_labels": 71.7, "test1_seismic": 286.0, "test1_labels": 35.8,
             "test2_seismic": 245.2, "test2_labels": 30.7}


def main():
    src, out = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    arr, checks = {}, {}
    for part, shp in EXPECT.items():
        for kind in ("seismic", "labels"):
            f = src / f"F3_{part}_{kind}.npy"
            a = np.load(f, mmap_mode="r")
            mb = f.stat().st_size / 1e6
            checks[f"{part}_{kind}"] = {"shape": list(a.shape), "dtype": str(a.dtype), "mb": round(mb, 1),
                                         "shape_ok": tuple(a.shape) == shp,
                                         "size_ok": abs(mb - ZENODO_MB[f"{part}_{kind}"]) < 0.2}
            arr[(part, kind)] = a
    if not all(c["shape_ok"] and c["size_ok"] for c in checks.values()):
        print(json.dumps(checks, indent=1)); raise SystemExit("F3 files do not match the published shapes/sizes")
    vol = {}
    for kind, dt in (("seismic", np.float32), ("labels", np.uint8)):
        v = np.zeros((601, 901, 255), dt)
        # test1 precedes train in inline (checked: seismic correlation across the joins 0.94-0.95, as within blocks;
        # the reverse order gives ~0.00); test2 continues in crossline with the same inline order
        v[:200, :701] = arr[("test1", kind)]
        v[200:, :701] = arr[("train", kind)]
        v[:, 701:] = arr[("test2", kind)]
        np.save(out / f"f3_{kind}.npy", v); vol[kind] = v
    lab = vol["labels"]
    vals, counts = np.unique(lab, return_counts=True)
    present = {int(c): float((lab == c).any(-1).mean()) for c in vals}
    frac = {int(c): float(n / lab.size) for c, n in zip(vals, counts)}
    eligible = [c for c in frac if present[c] >= 0.25]
    target = min(eligible, key=lambda c: frac[c])
    res = {"files": checks, "classes": {int(c): {"volume_fraction": frac[int(c)], "trace_presence": present[int(c)]} for c in vals},
           "target_class": int(target)}
    (out / "f3_rules.json").write_text(json.dumps(res, indent=1)); print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
