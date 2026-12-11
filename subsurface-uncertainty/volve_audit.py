#!/usr/bin/env python3
"""Phase 1 data audit for the Volve well logs (LAS).

Answers:
  * Which wells and log files are there, and which curve families does each well have?
  * Which wells can support a net-reservoir truth label (VSH + porosity, or GR as fallback)?
  * Net reservoir thickness and net-to-gross per well, in the target formation if tops are given.

Usage:
  python volve_audit.py --las-dir path/to/Volve/Well_logs --config phase1.toml --out audit_volve \
      [--tops tops.csv --tops-well-col Well --tops-surface-col Surface --tops-md-col MD]

The Volve release mixes LAS, DLIS, PDFs and images; this reads LAS only and lists
what it skipped. A file that fails to parse is reported, not fatal.
"""
from __future__ import annotations

import argparse
import csv
import re
import tomllib
import warnings
from collections import defaultdict
from pathlib import Path

import numpy as np

try:
    import lasio
except ImportError:  # pragma: no cover
    raise SystemExit("pip install lasio")

FAMILIES = ["GR", "RHOB", "NPHI", "DT", "PHI", "VSH", "SW", "PERM", "TVD", "SANDFLAG"]


def norm_well(name: str) -> str:
    """'NO 15/9-F-11 B', 'NO_15/9-F-11_B', '15_9-F-11 B' and '15/9-F-11B' -> '15/9-F-11B'."""
    s = name.upper().strip()
    s = re.sub(r"^NO[\s_]+", "", s)          # country prefix
    s = s.replace("_", " ")
    s = re.sub(r"^15\s*/?\s*9\s*-?\s*", "15/9-", s)          # '15 9-F-1', '15 9 F 14' -> '15/9-...'
    s = re.sub(r"^15/9-([A-Z])\s*-?\s*(\d+)", r"15/9-\1-\2", s)  # 'F 14', 'F5' -> 'F-14', 'F-5'
    return s.replace(" ", "")


def match_curves(mnemonics: list[str], aliases: dict[str, list[str]]) -> dict[str, str]:
    up = {m.upper(): m for m in mnemonics}
    found = {}
    for fam, names in aliases.items():
        for a in names:
            if a.upper() in up:
                found[fam] = up[a.upper()]
                break
    return found


def read_las(path: Path):
    import logging
    logging.getLogger("lasio").setLevel(logging.ERROR)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return lasio.read(str(path), ignore_header_errors=True)


def target_intervals(picks, top_name, base_name):
    """MD intervals inside the target formation from a well's picks.

    Deviated/horizontal wells can enter the formation several times (faulted or
    re-entered picks), so every Top starts an interval that runs to the next Base
    below it, or to the end of the log if there is none.
    """
    tops = sorted(md for s, md, *_ in picks if s == top_name)
    bases = sorted(md for s, md, *_ in picks if s == base_name)
    out = []
    for t in tops:
        end = next((b for b in bases if b > t), None)
        if out and out[-1][1] is not None and t <= out[-1][1]:
            continue  # already inside the previous interval
        if out and out[-1][1] is None:
            break
        out.append((t, end))
    return out


def md_tvd_table(picks):
    """(md, tvd) points from every pick with a TVD, for MD->TVD interpolation."""
    pts = sorted({(md, tvd) for _, md, tvd in picks if tvd is not None})
    if len(pts) < 2:
        return None
    md = np.array([a for a, _ in pts]); tvd = np.array([b for _, b in pts])
    return md, np.maximum.accumulate(tvd)  # TVD never decreases along the hole


def net_reservoir(las, fam: dict[str, str], intervals, cfg: dict, md_tvd=None):
    depth = np.asarray(las.index, dtype=float)
    if depth.size < 2:
        return None
    sel = np.isfinite(depth)
    if intervals:
        inside = np.zeros_like(sel)
        for t, b in intervals:
            inside |= (depth >= t) & ((depth <= b) if b is not None else True)
        sel &= inside
    if sel.sum() < 2:
        return None
    def gr_index():
        gr = np.asarray(las[fam["GR"]], float)
        lo, hi = np.nanpercentile(gr, [5, 95])  # whole log, so the target interval can be all sand
        return np.clip((gr - lo) / max(hi - lo, 1e-6), 0, 1)

    # Methods in order of fidelity to Equinor's own net-sand call (calibration in phase1.toml)
    if "SANDFLAG" in fam:
        sf = np.asarray(las[fam["SANDFLAG"]], float)
        valid = sel & np.isfinite(sf); net = valid & (sf > 0.5)
        method = "SAND_FLAG (Equinor)"
    else:
        if "VSH" in fam and "PHI" in fam:
            vsh = np.asarray(las[fam["VSH"]], float); phi = np.asarray(las[fam["PHI"]], float)
            vmax = cfg["vsh_max"]
            # Equinor's cutoffs are defined on shale volume (VSH) and effective porosity (PHIF/PHIE).
            # Clay volume (VCL) and total porosity (PHIT) both bias toward more net sand.
            same_basis = fam["VSH"].upper().startswith("VSH") and fam["PHI"].upper() in ("PHIF", "PHIE")
            method = "VSH+PHI" if same_basis else f"{fam['VSH']}+{fam['PHI']} (other basis)"
        elif "GR" in fam and ("PHI" in fam or "RHOB" in fam):
            vsh, vmax = gr_index(), cfg["vsh_max"]
            if "PHI" in fam:
                phi, method = np.asarray(las[fam["PHI"]], float), "GR-index+PHI"
            else:  # density porosity, sandstone matrix, water-based fluid
                rhob = np.asarray(las[fam["RHOB"]], float)
                phi = (cfg.get("rho_matrix", 2.65) - rhob) / (cfg.get("rho_matrix", 2.65) - cfg.get("rho_fluid", 1.0))
                method = "GR-index+density porosity"
        elif "GR" in fam:
            vsh, phi = gr_index(), None
            vmax, method = cfg.get("gr_index_max", 0.35), "GR-index only"
        else:
            return None
        valid = sel & np.isfinite(vsh) & (np.isfinite(phi) if phi is not None else True)
        net = valid & (vsh <= vmax) & ((phi >= cfg["phi_min"]) if phi is not None else True)
    step = np.abs(np.gradient(depth))
    gross_md = float(step[valid].sum()); net_md = float(step[net].sum())
    res = {"method": method, "gross_md": gross_md, "net_md": net_md,
           "ntg": net_md / gross_md if gross_md else float("nan"),
           "valid_fraction": float(valid.sum() / sel.sum())}
    tvd = None
    if "TVD" in fam:
        tvd = np.asarray(las[fam["TVD"]], float); res["tvd_source"] = "log"
    elif md_tvd is not None:
        m, t = md_tvd
        tvd = np.where((depth >= m[0]) & (depth <= m[-1]), np.interp(depth, m, t), np.nan)
        res["tvd_source"] = "picks"
    if tvd is not None:
        dt = np.abs(np.gradient(tvd))
        res["net_tvd"] = float(np.nansum(dt[net])); res["gross_tvd"] = float(np.nansum(dt[valid]))
    return res


def load_tops(path, wcol, scol, mcol):
    """Return {well: [(surface, md), ...]} from a CSV or a Petrel/RMS fixed-width picks file."""
    text = Path(path).read_text(encoding="utf-8-sig", errors="replace")
    tops = defaultdict(list)
    if "Surface name" in text and "-----" in text:  # e.g. Volve Well_picks_Volve_v1.dat
        spans = None
        lines = text.splitlines()
        for i, line in enumerate(lines):
            if line.strip().startswith("Well name") and i + 1 < len(lines) and "-----" in lines[i + 1]:
                names = line.split()
                # header words -> column spans from the dashed underline
                dash = lines[i + 1]
                cols, j = [], 0
                while j < len(dash):
                    if dash[j] == "-":
                        k = j
                        while k < len(dash) and dash[k] == "-":
                            k += 1
                        cols.append((j, k)); j = k
                    else:
                        j += 1
                hdr = [line[a:b].strip() for a, b in cols]
                spans = dict(zip(hdr, cols))
                continue
            if spans and line.startswith("  ") and line.strip() and "-----" not in line:
                get = lambda k: line[spans[k][0]:spans[k][1] + 1].strip() if k in spans else ""
                try:
                    md = float(get("MD"))
                except ValueError:
                    continue
                try:
                    tvd = float(get("TVD"))
                except ValueError:
                    tvd = None
                tops[norm_well(get("Well name"))].append((get("Surface name"), md, tvd))
        return tops
    with open(path, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            try:
                tops[norm_well(row[wcol])].append((row[scol].strip(), float(row[mcol]), None))
            except (KeyError, ValueError):
                continue
    return tops


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--las-dir", required=True)
    ap.add_argument("--config", default="phase1.toml")
    ap.add_argument("--out", default="audit_volve")
    ap.add_argument("--tops")
    ap.add_argument("--tops-well-col", default="Well")
    ap.add_argument("--tops-surface-col", default="Surface")
    ap.add_argument("--tops-md-col", default="MD")
    args = ap.parse_args()

    cfg = tomllib.loads(Path(args.config).read_text())["volve"]
    aliases = cfg["aliases"]
    out = Path(args.out); out.mkdir(parents=True, exist_ok=True)
    root = Path(args.las_dir)
    if not args.tops:  # Volve ships its picks as Well_picks_*.dat; use it if it sits with the logs
        found = sorted(root.rglob("Well_picks*.dat"))
        if found:
            args.tops = str(found[0])
            print(f"[volve] using tops file {found[0]}")
    tops = load_tops(args.tops, args.tops_well_col, args.tops_surface_col, args.tops_md_col) if args.tops else {}
    config_notes = []
    surfaces = {sn for picks in tops.values() for sn, *_ in picks}
    names_ok = bool(tops) and cfg["target_top"] in surfaces
    if tops and not names_ok:
        config_notes.append(f"target_top '{cfg['target_top']}' does not occur in the tops file, so no target "
                            f"intervals or absences were inferred. Surfaces in the file: {sorted(surfaces)}")
    below = set(cfg.get("below_target", []))

    all_files = [p for p in root.rglob("*") if p.is_file()]
    las_files = sorted(p for p in all_files if p.suffix.lower() == ".las")
    skipped = defaultdict(int)
    for p in all_files:
        if p.suffix.lower() != ".las":
            skipped[p.suffix.lower() or "(none)"] += 1

    files, failures = [], []
    wells = defaultdict(lambda: {"files": 0, "families": set(), "net": []})
    for p in las_files:
        try:
            las = read_las(p)
        except Exception as e:  # noqa: BLE001 - report and continue
            failures.append((str(p.relative_to(root)), repr(e)[:200]))
            continue
        if len(las.curves) < 2 or np.asarray(las.index).size < 2:
            failures.append((str(p.relative_to(root)), "no curves or fewer than 2 samples"))
            continue
        hdr_well = str(las.well["WELL"].value).strip() if "WELL" in las.well else ""
        # Volve file names are generic (WLC_PETRO_COMPUTED_OUTPUT_1.LAS): fall back to the folder name
        well = norm_well(hdr_well or p.parent.name)
        mn = [c.mnemonic for c in las.curves[1:]]
        fam = match_curves(mn, aliases)
        depth = np.asarray(las.index, float)
        cov = {}
        for f_, m in fam.items():
            v = np.asarray(las[m], float)
            cov[f_] = float(np.isfinite(v).mean()) if v.size else 0.0
        ivs = target_intervals(tops.get(well, []), cfg["target_top"], cfg["target_base"]) if names_ok else []
        picked_below = any(sn in below for sn, *_ in tops.get(well, []))
        absent = names_ok and well in tops and not ivs and picked_below
        not_reached = names_ok and well in tops and not ivs and not picked_below
        if not_reached:
            nr = None  # e.g. only shallow picks: we cannot tell where the target is
        elif absent:
            # picked well with no target-formation picks: the formation is absent (eroded/faulted out)
            nr = ({"method": "target absent (picks)", "gross_md": 0.0, "net_md": 0.0, "ntg": 0.0,
                   "valid_fraction": 1.0, "net_tvd": 0.0, "gross_tvd": 0.0, "tvd_source": "picks"}
                  if fam.get("VSH") or fam.get("GR") else None)
        else:
            nr = net_reservoir(las, fam, ivs, cfg, md_tvd_table(tops.get(well, [])))
        idx_unit = las.curves[0].unit if las.curves else ""
        files.append({
            "file": str(p.relative_to(root)), "well": well, "index": las.curves[0].mnemonic if las.curves else "",
            "index_unit": idx_unit, "start": float(np.nanmin(depth)) if depth.size else None,
            "stop": float(np.nanmax(depth)) if depth.size else None, "n_samples": int(depth.size),
            "n_curves": len(mn), "families": ";".join(f"{k}={fam[k]}({cov[k]:.0%})" for k in fam),
            "target_interval": (f"tops ({len(ivs)} entr{'y' if len(ivs) == 1 else 'ies'})" if ivs else
                                ("target absent" if absent else ("target not reached/picked" if not_reached else "whole log"))),
            "net_method": nr["method"] if nr else "", "net_md": round(nr["net_md"], 2) if nr else None,
            "ntg": round(nr["ntg"], 3) if nr else None,
        })
        w = wells[well]; w["files"] += 1; w["families"] |= set(fam)
        if nr:
            w["net"].append((nr, str(p.relative_to(root)), bool(ivs) or absent))

    with open(out / "volve_files.csv", "w", newline="") as f:
        if files:
            dw = csv.DictWriter(f, fieldnames=list(files[0].keys())); dw.writeheader(); dw.writerows(files)

    rank = {"SAND_FLAG (Equinor)": 0, "target absent (picks)": 0, "VSH+PHI": 1, "GR-index+PHI": 2,
            "GR-index+density porosity": 3, "GR-index only": 5}
    rank_of = lambda m: rank.get(m, 4)  # e.g. "VCL+PHIT (other basis)"
    rows = []
    for well, w in sorted(wells.items()):
        usable = [t for t in w["net"] if t[0]["method"] == "target absent (picks)" or t[0]["gross_md"] > 0]
        best = sorted(usable, key=lambda t: (not t[2], rank_of(t[0]["method"]), -t[0]["gross_md"]))[0] if usable else None
        row = {"well": well, "files": w["files"], **{f: ("x" if f in w["families"] else "") for f in FAMILIES}}
        row.update({
            "truth_label_ready": ("yes" if best and best[0]["method"] in ("SAND_FLAG (Equinor)", "VSH+PHI", "target absent (picks)")
                                  else ("partial" if best else
                                  ("no (permeability only)" if w["families"] == {"PERM"} else "no"))),
            "net_method": best[0]["method"] if best else "",
            "interval": (("target absent" if best[0]["method"] == "target absent (picks)" else "tops")
                         if best[2] else "whole log") if best else "",
            "net_md": round(best[0]["net_md"], 1) if best else "", "ntg": round(best[0]["ntg"], 3) if best else "",
            "net_tvd": round(best[0].get("net_tvd", float("nan")), 1) if best and "net_tvd" in best[0] else "",
            "tvd_source": best[0].get("tvd_source", "") if best else "",
            "in_tops_file": "yes" if well in tops else "no",
            "source_file": best[1] if best else "",
        })
        rows.append(row)
    with open(out / "volve_wells.csv", "w", newline="") as f:
        if rows:
            dw = csv.DictWriter(f, fieldnames=list(rows[0].keys())); dw.writeheader(); dw.writerows(rows)

    L = ["# Volve well-log audit\n",
         f"{len(las_files)} LAS files read from `{root}`, {len(failures)} failed to parse, "
         f"{len(wells)} distinct wells. Cutoffs: VSH ≤ {cfg['vsh_max']}, PHI ≥ {cfg['phi_min']} (ASSUMPTION).\n"]
    for n in config_notes:
        L.append(f"**Config problem:** {n}\n")
    if not tops:
        L.append("**No tops file given:** net reservoir is over the whole log, not the Hugin Formation. "
                 "Supply `--tops` before using these numbers.\n")
    if skipped:
        L.append("Not read (non-LAS): " + ", ".join(f"{k} ×{v}" for k, v in sorted(skipped.items())) + ". "
                 "DLIS files may hold curves missing from LAS; convert with `dlisio` if a well comes up short.\n")
    ready = [r for r in rows if r["truth_label_ready"] == "yes"]
    partial = [r for r in rows if r["truth_label_ready"] == "partial"]
    L.append(f"## Wells usable as net-reservoir truth: {len(ready)} of {len(rows)} (+{len(partial)} partial)\n")
    L.append("Truth quality: `SAND_FLAG (Equinor)` is Equinor's own net-sand call (Hugin: PHIF > 0.10 and VSH < 0.50, "
             "per the Volve CPI reports). `VSH+PHI` uses the same cutoffs (98.9% agreement with SAND_FLAG). "
             "**Partial** wells rely on a gamma-ray index (≤ gr_index_max; ~80% agreement with SAND_FLAG) or on "
             "curves on another basis (clay volume / total porosity, which overstate net); use them for "
             "net-to-gross with wide error bars, not as hard truth.\n")
    L.append("| well | files | " + " | ".join(FAMILIES) + " | truth | method | interval | net MD | N/G | net TVD | TVD from |")
    L.append("|---|---|" + "---|" * len(FAMILIES) + "---|---|---|---|---|---|---|")
    for r in rows:
        L.append(f"| {r['well']} | {r['files']} | " + " | ".join(r[f] for f in FAMILIES) +
                 f" | {r['truth_label_ready']} | {r['net_method']} | {r['interval']} | {r['net_md']} | {r['ntg']} | "
                 f"{r['net_tvd']} | {r['tvd_source']} |")
    no_tops = [r["well"] for r in rows if r["truth_label_ready"] == "yes" and r["interval"] == "whole log"]
    if tops and no_tops:
        L.append(f"\nTruth-ready wells with no target-formation picks (net counted over the whole log): "
                 f"{', '.join(no_tops)}. Check the tops file before using them.")
    if failures:
        L.append("\n## Parse failures\n" + "\n".join(f"- `{a}`: {b}" for a, b in failures))
    L.append("\nNet thickness in MD overstates true thickness in deviated wells; prefer TVD where present.\n")
    (out / "report.md").write_text("\n".join(L))
    print(f"[volve] {len(las_files)} LAS, {len(wells)} wells, {len(ready)} truth-ready -> {out}/report.md")


if __name__ == "__main__":
    main()
