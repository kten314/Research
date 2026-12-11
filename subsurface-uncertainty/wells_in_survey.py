#!/usr/bin/env python3
"""Flag which wells fall inside (or within a margin of) a seismic survey outline.

Inputs (same projected CRS for both, e.g. NZTM2000 metres):
  --wells   CSV with columns: well, x, y   (+ any others, passed through)
  --outline CSV with columns: x, y       (polygon vertices in order; e.g. the four
            corner coordinates from the Parihaka acquisition/processing report)

Usage:
  python wells_in_survey.py --wells nzpam_wells.csv --outline parihaka_outline.csv --margin 2000
"""
import argparse
import csv

import numpy as np
from matplotlib.path import Path as MplPath


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--wells", required=True)
    ap.add_argument("--outline", required=True)
    ap.add_argument("--margin", type=float, default=0.0, help="also flag wells within this distance (m)")
    ap.add_argument("--out", default="wells_in_survey.csv")
    a = ap.parse_args()

    with open(a.outline, newline="", encoding="utf-8-sig") as f:
        poly = np.array([[float(r["x"]), float(r["y"])] for r in csv.DictReader(f)])
    path = MplPath(poly, closed=True)
    edges = np.vstack([poly, poly[:1]])

    def dist_to_outline(p):
        d = np.inf
        for p0, p1 in zip(edges[:-1], edges[1:]):
            v, w = p1 - p0, p - p0
            t = np.clip(w @ v / max(v @ v, 1e-12), 0, 1)
            d = min(d, float(np.linalg.norm(w - t * v)))
        return d

    rows = []
    with open(a.wells, newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            p = np.array([float(r["x"]), float(r["y"])])
            inside = bool(path.contains_point(p))
            d = 0.0 if inside else dist_to_outline(p)
            r.update({"inside": inside, "distance_to_outline_m": round(d, 1),
                      "use": "inside" if inside else ("margin" if d <= a.margin else "")})
            rows.append(r)
    with open(a.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    n_in = sum(r["inside"] for r in rows); n_m = sum(r["use"] == "margin" for r in rows)
    print(f"{n_in} wells inside, {n_m} within {a.margin:g} m -> {a.out}")


if __name__ == "__main__":
    main()
