#!/usr/bin/env python3
"""REGISTRY #20: wells-only inputs for the PFN on the real benchmarks (same wells and candidates as ik_mapblk).

Positions are (il, xl) / max(n_il, n_xl); net = target samples in the eval window / H, from the wells' facies columns.
Output (integers; the PFN divides): {"M", "H", "folds": {f: {"c_il", "c_xl"}} in scoring.py's candidate order, "wells": {"n<N>_f<f>": {"il", "xl", "cnt"}}}.
Usage: python experiments/eval20_inputs.py parihaka|f3 OUT.json
"""
import json, sys, tomllib
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "experiments"))
from parihaka_audit import load_array, to_il_xl_z  # noqa: E402
from scoring import reservoir_lut  # noqa: E402
from wells import fold_masks  # noqa: E402
DS = {"parihaka": dict(labels="/mnt/user-data/uploads/phase1/data/parihaka_full/parihaka_labels_train.npz", config=str(ROOT / "phase1.toml"),
                       split="/tmp/apf_h20/split.json", bench="/tmp/ikpar_map"),
      "f3": dict(labels="/tmp/f3/f3_labels.npy", config="/tmp/f3/f3.toml", split="/tmp/f3/audit/split.json", bench="/tmp/f3/bench")}

if __name__ == "__main__":
    ds, outp = sys.argv[1], sys.argv[2]; D = DS[ds]
    cfg = tomllib.loads(Path(D["config"]).read_text()); dec = cfg["decision"]; split = json.loads(Path(D["split"]).read_text())
    lab = to_il_xl_z(load_array(D["labels"]), cfg["parihaka"]["axis_order"], []); n_il, n_xl, n_z = lab.shape; lut = reservoir_lut(cfg, lab); del lab
    z0, z1 = dec["eval_window_samples"]; z1 = n_z if z1 == -1 else min(z1, n_z); H = dec["net_thickness_samples"]; M = max(n_il, n_xl)
    sp = dec["candidate_spacing_traces"]; lat = np.zeros((n_il, n_xl), bool); lat[sp // 2::sp, sp // 2::sp] = True
    out = {"M": M, "H": H, "folds": {}, "wells": {}}
    for fold in range(4):
        test, _ = fold_masks(split, fold, (n_il, n_xl)); ci, cx = np.nonzero(lat & test)
        out["folds"][str(fold)] = {"c_il": ci.tolist(), "c_xl": cx.tolist()}
        for n in (5, 15, 40, 300):
            W = np.load(f"{D['bench']}/wells_n{n}_f{fold}.npz")
            cnt = lut[W["facies"][:, z0:z1].astype(np.int64)].sum(1)
            out["wells"][f"n{n}_f{fold}"] = {"il": W["il"].astype(int).tolist(), "xl": W["xl"].astype(int).tolist(), "cnt": cnt.astype(int).tolist()}
    json.dump(out, open(outp, "w"), separators=(",", ":")); print(ds, "wrote", len(out["wells"]), "well sets; M", M, "H", H)
