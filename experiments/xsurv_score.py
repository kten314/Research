#!/usr/bin/env python3
"""Score REGISTRY #17 (xsurv) locally from the notebook's compact output, with the current scoring.py.

The notebook prints one line per (dataset, well set, fold):  XS_RUN <ds>_<tag>_f<fold> {"n", "ci0", "p", "vol", "voxel_brier"}
p = calibrated P(success) at this fold's candidates (scoring.py's lattice order), vol = realizations x test blocks of
connected reservoir per trace. scoring.py is run with a model cache built from these; its voxel metrics need the
realization mean, which is not transferred, so they are replaced by the notebook's voxel Brier (ECE left empty).

Usage: python experiments/xsurv_score.py LOG.txt [LOG2.txt ...]
"""
import json, subprocess, sys, tomllib
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from parihaka_audit import load_array, to_il_xl_z  # noqa: E402
from wells import fold_masks  # noqa: E402

DS = {"parihaka": dict(labels="/mnt/user-data/uploads/phase1/data/parihaka_full/parihaka_labels_train.npz", config=str(ROOT / "phase1.toml"),
                       split="/tmp/apf_h20/split.json", lin="/tmp/apf_h20/lineament_map.npy", bench="/tmp/ikpar_map"),
      "f3": dict(labels="/tmp/f3/f3_labels.npy", config="/tmp/f3/f3.toml", split="/tmp/f3/audit/split.json",
                 lin="/tmp/f3/audit/lineament_map.npy", bench="/tmp/f3/bench")}

runs = {}
for f in sys.argv[1:]:
    for line in open(f):
        if line.startswith("XS_RUN "):
            _, name, js = line.rstrip("\n").split(" ", 2); runs[name] = json.loads(js)
print(f"{len(runs)} runs")
shapes = {}
for name, rec in sorted(runs.items()):
    ds, tag, fold = name.split("_"); fold = int(fold[1:]); D = DS[ds]
    cfg = tomllib.loads(Path(D["config"]).read_text()); dec = cfg["decision"]; split = json.loads(Path(D["split"]).read_text())
    if ds not in shapes:
        lab = to_il_xl_z(load_array(D["labels"]), cfg["parihaka"]["axis_order"], []); shapes[ds] = lab.shape; del lab
    n_il, n_xl, n_z = shapes[ds]; z0, z1 = dec["eval_window_samples"]; z1 = n_z if z1 == -1 else min(z1, n_z)
    sp = dec["candidate_spacing_traces"]; lat = np.zeros((n_il, n_xl), bool); lat[sp // 2::sp, sp // 2::sp] = True
    test, _ = fold_masks(split, fold, (n_il, n_xl)); ci, cx = np.nonzero(lat & test)
    assert len(ci) == rec["n"] and ci[0] == rec["ci0"], f"{name}: candidates differ"
    out = Path(D["bench"]) / "scores" / f"xsurv_{tag}_f{fold}"
    cache = Path("/tmp") / f"xsurv_cache_{name}.npz"
    np.savez(cache, ci=ci, cx=cx, p_model=np.array(rec["p"]), mean_res=np.zeros((n_il, n_xl, z1 - z0), np.float16),
             method="xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes",
             vol_real=np.array(rec["vol"]))
    (Path("/tmp") / "xsurv_empty").mkdir(exist_ok=True)
    r = subprocess.run([sys.executable, str(ROOT / "scoring.py"), "--labels", D["labels"], "--config", D["config"], "--split", D["split"],
                        "--fold", str(fold), "--wells", f"{D['bench']}/wells_{tag}_f{fold}.npz", "--lineament", D["lin"],
                        "--realizations", "/tmp/xsurv_empty", "--window-only", "--name", "xsurv", "--model-cache", str(cache),
                        "--out", str(out)], capture_output=True, text=True)
    cache.unlink()
    if r.returncode: print(r.stderr[-3000:]); raise SystemExit(f"{name}: scoring failed")
    sj = json.loads((out / "scores.json").read_text())
    sj["results"]["xsurv"]["voxel"] = {"brier": rec["voxel_brier"], "ece": None, "note": "computed in the notebook"}
    (out / "scores.json").write_text(json.dumps(sj, indent=1))
    print(f"{name}: Brier {sj['results']['xsurv']['brier']:.3f} AUC {sj['results']['xsurv']['auc']:.3f}")

for ds in sorted({n.split("_")[0] for n in runs}):
    D = DS[ds]
    for tag in sorted({n.split("_")[1] for n in runs if n.startswith(ds)}, key=lambda t: int(t[1:])):
        rs = sorted(str(p) for p in (Path(D["bench"]) / "scores").glob(f"xsurv_{tag}_f*"))
        refs = [r.replace(f"xsurv_{tag}", f"mapblk_{tag}") for r in rs]
        subprocess.run([sys.executable, str(ROOT / "pool_scores.py"), "--runs", *rs, "--model", "xsurv", "--out",
                        f"{D['bench']}/paired_xsurv_{tag}", "--ref-runs", *refs, "--ref-model", "ik_mapblk"], check=True, capture_output=True)
        print(ds, tag, open(f"{D['bench']}/paired_xsurv_{tag}/report.md").read().split("**Paired")[1].split("\n")[0][:220])
