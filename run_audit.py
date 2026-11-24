#!/usr/bin/env python3
"""One-step Parihaka audit: checks packages, downloads the data once, runs the audit.

Works from Terminal (`python3 run_audit.py`), IDLE (open this file, press F5),
Kaggle and Colab. Settings via environment variables (all optional):
  PARIHAKA_DATA  folder holding the volumes (default: ./data/parihaka_full if it holds data,
                 else ./data/parihaka). Recognised files: *seismic*.npy + *label*.npy (mirror)
                 or *data_train*.npz + *labels_train*.npz (AIcrowd / Mendeley release).
  AUDIT_OUT      output folder (default: ./audit_parihaka_full for the full volume,
                 else ./audit_parihaka)
  CC_STRIDE      force the connectivity stride (default: chosen from installed RAM)

Data source: Hugging Face mirror SRaha23/parihaka-taranaki (layout inline, crossline, time;
labels 0-5). It is a redistribution: cite the original SEG 2020 / NZP&M / Chevron release.
Download is ~2.3 GB.
"""
import glob
import importlib.util
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
REPO = "SRaha23/parihaka-taranaki"


def need(mods):
    missing = [m for m in mods if importlib.util.find_spec(m) is None]
    if not missing:
        return
    pkgs = " ".join("huggingface_hub" if m == "huggingface_hub" else m for m in missing)
    cmd = f'"{sys.executable}" -m pip install {pkgs}'
    print(f"Missing packages: {', '.join(missing)}\nInstall with:\n  {cmd}\n")
    try:
        ans = input("Install them now into this Python? [y/N] ").strip().lower()
    except EOFError:
        ans = ""
    if ans != "y":
        sys.exit("Stopped. Run the command above, then run this file again.")
    subprocess.run([sys.executable, "-m", "pip", "install", *missing], check=True)
    # pip may fall back to a per-user folder that did not exist when Python started,
    # so it is not on sys.path yet: add it (and the main site folder) before importing.
    import site
    for d in [site.getusersitepackages(), *site.getsitepackages()]:
        if os.path.isdir(d) and d not in sys.path:
            site.addsitedir(d)
    importlib.invalidate_caches()
    still = [m for m in missing if importlib.util.find_spec(m) is None]
    if still:
        sys.exit(f"Installed, but {', '.join(still)} still not importable in this session. "
                 "Run this file again (F5); a fresh start will pick them up.")


def ram_gb():
    try:
        return os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 1e9
    except (ValueError, OSError, AttributeError):
        return None


def find(folder, *patterns):
    for pattern in patterns:
        hits = sorted(glob.glob(str(Path(folder) / "**" / pattern), recursive=True))
        if hits:
            return hits[0]
    return None


SEIS = ("*data_train*.npz", "*seismic*.npy")
LABS = ("*labels_train*.npz", "*label*.npy")


def main():
    need(["numpy", "scipy", "matplotlib"])
    full = HERE / "data" / "parihaka_full"
    if "PARIHAKA_DATA" in os.environ:
        data = Path(os.environ["PARIHAKA_DATA"])
    elif find(full, *SEIS) and find(full, *LABS):
        data = full
    else:
        data = HERE / "data" / "parihaka"
    seis, labs = find(data, *SEIS), find(data, *LABS)
    if not (seis and labs):
        need(["huggingface_hub"])
        free = shutil.disk_usage(data.parent if data.parent.exists() else HERE).free / 1e9
        if free < 4:
            sys.exit(f"Only {free:.1f} GB free; the download needs ~2.3 GB plus room for outputs.")
        from huggingface_hub import snapshot_download
        print(f"Downloading Parihaka (~2.3 GB) from {REPO} into {data} ...")
        snapshot_download(repo_id=REPO, repo_type="dataset", allow_patterns=["*.npy", "*.md"],
                          local_dir=str(data))
        seis, labs = find(data, *SEIS), find(data, *LABS)
        if not (seis and labs):
            sys.exit(f"Download finished but no *seismic*.npy / *label*.npy found in {data}")
    print(f"Seismic: {seis}\nLabels:  {labs}")

    ram = ram_gb()
    stride = os.environ.get("CC_STRIDE") or ("1" if ram is None or ram >= 14 else "2")
    print(f"RAM: {ram:.0f} GB -> --cc-stride {stride}" if ram else f"RAM unknown -> --cc-stride {stride}")

    default_out = "audit_parihaka_full" if data == full else "audit_parihaka"
    out = Path(os.environ.get("AUDIT_OUT", HERE / default_out))
    r = subprocess.run([sys.executable, str(HERE / "parihaka_audit.py"), "--seismic", seis, "--labels", labs,
                        "--config", str(HERE / "phase1.toml"), "--out", str(out), "--cc-stride", stride],
                       capture_output=True, text=True)
    print(r.stdout)  # captured so it shows up in IDLE too
    if r.returncode != 0:
        sys.exit(f"The audit stopped:\n{r.stderr.strip()[-1500:]}")
    archive = shutil.make_archive(str(out), "zip", root_dir=out)
    print(f"\nDone. Read {out / 'report.md'} ('Check these first' section first).\n"
          f"Everything zipped at {archive}")


if __name__ == "__main__":
    main()
