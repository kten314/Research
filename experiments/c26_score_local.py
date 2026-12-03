#!/usr/bin/env python3
"""REGISTRY #26: score the C1 generator locally from Kaggle's compact export (export26.json, from c26_real.py export).

Each run carries per-candidate P (hex bytes, P = byte / 255) and per-realization block volumes (vol_real), so scoring.py
computes both the per-candidate scores and the joint block metrics against the local labels, as for ik_mapblk.
Usage: python experiments/c26_score_local.py EXPORT26.json
"""
import json, subprocess, sys, tomllib
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT))
from parihaka_audit import load_array, to_il_xl_z  # noqa: E402
from wells import fold_masks  # noqa: E402
sys.path.insert(0, str(ROOT / "experiments"))
DS = {"parihaka": dict(labels="/mnt/user-data/uploads/phase1/data/parihaka_full/parihaka_labels_train.npz", config=str(ROOT / "phase1.toml"),
                       split="/tmp/apf_h20/split.json", lin="/tmp/apf_h20/lineament_map.npy", bench="/tmp/ikpar_map"),
      "f3": dict(labels="/tmp/f3/f3_labels.npy", config="/tmp/f3/f3.toml", split="/tmp/f3/audit/split.json",
                 lin="/tmp/f3/audit/lineament_map.npy", bench="/tmp/f3/bench")}   # as unet_score_local.py

MODEL = "c26"
exp = json.load(open(sys.argv[1]))
for ds in ("parihaka", "f3"):
    D = DS[ds]; runs = {k: v for k, v in exp.items() if k.startswith(ds + "_")}
    if not runs:
        continue
    cfg = tomllib.loads(Path(D["config"]).read_text()); dec = cfg["decision"]; split = json.loads(Path(D["split"]).read_text())
    lab = to_il_xl_z(load_array(D["labels"]), cfg["parihaka"]["axis_order"], []); n_il, n_xl, n_z = lab.shape; del lab
    z0, z1 = dec["eval_window_samples"]; z1 = n_z if z1 == -1 else min(z1, n_z)
    sp = dec["candidate_spacing_traces"]; lat = np.zeros((n_il, n_xl), bool); lat[sp // 2::sp, sp // 2::sp] = True
    for name, rec in sorted(runs.items()):
        tag, fold = name.split("_")[1], int(name.split("_")[2][1:])
        test, _ = fold_masks(split, fold, (n_il, n_xl)); ci, cx = np.nonzero(lat & test)
        assert len(ci) == rec["n"] and ci[0] == rec["il0"] and cx[0] == rec["xl0"], f"{name}: candidates differ"
        p = np.array([int(rec["p8"][2 * i:2 * i + 2], 16) for i in range(rec["n"])]) / 255.0
        out = Path(D["bench"]) / "scores" / f"{MODEL}_{tag}_f{fold}"; cache = Path(f"/tmp/{MODEL}_cache_{ds}_{tag}_{fold}.npz")
        np.savez(cache, ci=ci, cx=cx, p_model=p, mean_res=np.zeros((n_il, n_xl, z1 - z0), np.float16), vol_real=np.array(rec["vol"]),
                 method=f"{MODEL}: generator realizations scored on Kaggle; per-candidate P and block volumes transferred")
        Path("/tmp/empty_real").mkdir(exist_ok=True)
        r = subprocess.run([sys.executable, str(ROOT / "scoring.py"), "--labels", D["labels"], "--config", D["config"], "--split", D["split"],
                            "--fold", str(fold), "--wells", f"{D['bench']}/wells_{tag}_f{fold}.npz", "--lineament", D["lin"],
                            "--realizations", "/tmp/empty_real", "--window-only", "--name", MODEL, "--model-cache", str(cache), "--out", str(out)],
                           capture_output=True, text=True)
        cache.unlink()
        if r.returncode:
            print(r.stderr[-3000:]); raise SystemExit(name)
        sj = json.loads((out / "scores.json").read_text()); sj["results"][MODEL].pop("voxel", None); (out / "scores.json").write_text(json.dumps(sj, indent=1))
        j = sj["results"][MODEL].get("joint", {})
        print(f"{name}: Brier {sj['results'][MODEL]['brier']:.3f} AUC {sj['results'][MODEL]['auc']:.3f} "
              f"joint CRPS {j.get('mean_crps', float('nan')):.2f} cov80 {j.get('coverage_80', float('nan')):.2f}")
