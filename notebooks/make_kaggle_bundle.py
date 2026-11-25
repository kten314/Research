"""Pack what the U-Net notebook needs (besides the seismic and labels) into one zip for a Kaggle dataset.

    python notebooks/make_kaggle_bundle.py --config phase1.toml --split-dir audit_parihaka_full \
        --wells WELLS_DIR --bench map=SCORES_DIR/map --bench mapseis=SCORES_DIR/mapseis --out phase1_kaggle.zip

--wells   folder holding wells_n{N}_f{F}.npz (the pseudo-wells every baseline was conditioned on)
--bench   NAME=PREFIX: score folders PREFIX_n{N}_f{F} (from scoring.py) of a baseline, copied as bench/NAME_n{N}_f{F}
          (PREFIX may also be a glob prefix such as runs/ik_parihaka/scores/n for folders named n15_f0)
"""
import argparse
import glob
import re
import shutil
import zipfile
from pathlib import Path

CODE = ["parihaka_audit.py", "wells.py", "scoring.py", "pool_scores.py", "baseline_ik.py"]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config", required=True); ap.add_argument("--split-dir", required=True)
    ap.add_argument("--wells", required=True); ap.add_argument("--bench", nargs="*", default=[])
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    here = Path(__file__).resolve().parent.parent
    stage = Path(a.out).with_suffix("")
    shutil.rmtree(stage, ignore_errors=True)
    root = stage / "phase1_kaggle"
    (root / "split").mkdir(parents=True); (root / "wells").mkdir(); (root / "bench").mkdir()
    for f in CODE:
        shutil.copy(here / f, root / f)
    shutil.copy(a.config, root / "phase1.toml")
    for f in ["split.json", "lineament_map.npy"]:
        shutil.copy(Path(a.split_dir) / f, root / "split" / f)
    wells = sorted(Path(a.wells).glob("wells_n*_f*.npz"))
    for w in wells:
        shutil.copy(w, root / "wells" / w.name)
    n_bench = 0
    for spec in a.bench:
        name, prefix = spec.split("=", 1)
        for d in sorted(glob.glob(prefix + "*_f*")):
            m = re.search(r"n(\d+)_f(\d+)$", d)
            if not m or not (Path(d) / "candidates.csv").exists():
                continue
            dst = root / "bench" / f"{name}_n{m.group(1)}_f{m.group(2)}"
            dst.mkdir()
            for f in ["candidates.csv", "scores.json"]:
                shutil.copy(Path(d) / f, dst / f)
            n_bench += 1
    with zipfile.ZipFile(a.out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(root.rglob("*")):
            if p.is_file():
                z.write(p, p.relative_to(stage))
    shutil.rmtree(stage)
    print(f"[bundle] {len(wells)} well sets, {n_bench} benchmark score folders -> {a.out}")


if __name__ == "__main__":
    main()
