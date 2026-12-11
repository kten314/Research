#!/usr/bin/env python3
"""Score a U-Net run (#10 / #15) locally from the notebook's compact export, with the current scoring.py.

Export format (export/unetcwf_runs.json): {"<NAME>_<tag>_f<fold>": {"n", "il0", "xl0", "p": [...]}}, p in scoring.py's
candidate order. Joint (block-volume) metrics are not available (realizations are not transferred).
Usage: python experiments/unet_score_local.py EXPORT.json DATASET(parihaka|f3) MODEL_NAME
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
                 lin="/tmp/f3/audit/lineament_map.npy", bench="/tmp/f3/bench")}
exp, ds, model = sys.argv[1], sys.argv[2], sys.argv[3]; D = DS[ds]
runs = json.load(open(exp))
cfg = tomllib.loads(Path(D["config"]).read_text()); dec = cfg["decision"]; split = json.loads(Path(D["split"]).read_text())
lab = to_il_xl_z(load_array(D["labels"]), cfg["parihaka"]["axis_order"], []); n_il, n_xl, n_z = lab.shape; del lab
z0, z1 = dec["eval_window_samples"]; z1 = n_z if z1 == -1 else min(z1, n_z)
sp = dec["candidate_spacing_traces"]; lat = np.zeros((n_il, n_xl), bool); lat[sp // 2::sp, sp // 2::sp] = True
for name, rec in sorted(runs.items()):
    tag, fold = name.split("_")[-2], int(name.split("_")[-1][1:])
    test, _ = fold_masks(split, fold, (n_il, n_xl)); ci, cx = np.nonzero(lat & test)
    assert len(ci) == rec["n"] and ci[0] == rec["il0"] and cx[0] == rec["xl0"], f"{name}: candidates differ"
    out = Path(D["bench"]) / "scores" / f"{model}_{tag}_f{fold}"; cache = Path(f"/tmp/{model}_cache_{tag}_{fold}.npz")
    np.savez(cache, ci=ci, cx=cx, p_model=np.array(rec["p"]), mean_res=np.zeros((n_il, n_xl, z1 - z0), np.float16),
             method=f"{model}: scored locally from the notebook's candidate P (no realizations transferred)")
    Path("/tmp/empty_real").mkdir(exist_ok=True)
    r = subprocess.run([sys.executable, str(ROOT / "scoring.py"), "--labels", D["labels"], "--config", D["config"], "--split", D["split"],
                        "--fold", str(fold), "--wells", f"{D['bench']}/wells_{tag}_f{fold}.npz", "--lineament", D["lin"],
                        "--realizations", "/tmp/empty_real", "--window-only", "--name", model, "--model-cache", str(cache), "--out", str(out)],
                       capture_output=True, text=True)
    cache.unlink()
    if r.returncode: print(r.stderr[-3000:]); raise SystemExit(name)
    sj = json.loads((out / "scores.json").read_text()); sj["results"][model].pop("voxel", None); (out / "scores.json").write_text(json.dumps(sj, indent=1))
    print(f"{name}: Brier {sj['results'][model]['brier']:.3f} AUC {sj['results'][model]['auc']:.3f}")
for tag in sorted({n.split("_")[-2] for n in runs}, key=lambda t: int(t[1:])):
    rs = sorted(str(p) for p in (Path(D["bench"]) / "scores").glob(f"{model}_{tag}_f*"))
    subprocess.run([sys.executable, str(ROOT / "pool_scores.py"), "--runs", *rs, "--model", model, "--out", f"{D['bench']}/paired_{model}_{tag}",
                    "--ref-runs", *[r.replace(f"{model}_{tag}", f"mapblk_{tag}") for r in rs], "--ref-model", "ik_mapblk"], check=True, capture_output=True)
    print(ds, tag, open(f"{D['bench']}/paired_{model}_{tag}/report.md").read().split("**Paired")[1].split("\n")[0][:240])
