"""Rebuild U-Net score folders from the CANDS_JSON line the notebook prints last (when its output files
are out of reach). The U-Net's P(success) per candidate does not depend on the well set, so each
benchmark folder (same candidates, truth and covariates) is copied with a 'unet' column added.

    python notebooks/rebuild_from_cands.py --cands cands.json --bench runs/ik_parihaka/scores \
        --bench-prefix n --wells 5 15 40 --out runs/unet/scores
Then pool with pool_scores.py as usual (--model unet).
"""
import argparse
import csv
import json
from pathlib import Path


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cands", required=True, help="file holding the JSON after 'CANDS_JSON=' (or the whole line)")
    ap.add_argument("--bench", required=True, help="folder with benchmark score folders")
    ap.add_argument("--bench-prefix", default="n", help="benchmark folders are PREFIX{N}_f{F}")
    ap.add_argument("--wells", nargs="+", type=int, required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    txt = Path(a.cands).read_text().strip()
    cands = json.loads(txt.split("CANDS_JSON=", 1)[-1])
    for key, rows in cands.items():                      # key like unet_n15_f3
        fold = key.rsplit("_f", 1)[1]
        p = {(str(il), str(xl)): v for il, xl, v in rows}
        for n in a.wells:
            src = Path(a.bench) / f"{a.bench_prefix}{n}_f{fold}"
            dst = Path(a.out) / f"unet_n{n}_f{fold}"; dst.mkdir(parents=True, exist_ok=True)
            (dst / "scores.json").write_text((src / "scores.json").read_text())
            with open(src / "candidates.csv") as fi:
                rd = list(csv.DictReader(fi))
            missing = [r for r in rd if (r["il"], r["xl"]) not in p]
            if missing:
                raise SystemExit(f"{len(missing)} candidates of {src} are not in {key}")
            with open(dst / "candidates.csv", "w", newline="") as fo:
                w = csv.DictWriter(fo, fieldnames=list(rd[0].keys()) + ["unet"])
                w.writeheader()
                for r in rd:
                    w.writerow(r | {"unet": p[(r["il"], r["xl"])]})
    print(f"[rebuild] {len(cands)} folds x {len(a.wells)} well sets -> {a.out}")


if __name__ == "__main__":
    main()
