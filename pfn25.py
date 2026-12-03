#!/usr/bin/env python3
"""REGISTRY #25 (stage C0): B2'' = the #23 recipe (pfn23.py) on prior v6, seed 3. Same commands and flags as pfn23.py."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import prior6  # noqa: E402
prior6.install()                     # every prior4.sample_map call (bank, learning check) now draws from prior v6
import pfn23  # noqa: E402
pfn23.SEED = 3

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["bank", "train", "check", "eval"])
    ap.add_argument("--out"); ap.add_argument("--bank"); ap.add_argument("--maps", type=int, default=60000); ap.add_argument("--procs", type=int, default=4)
    ap.add_argument("--steps", type=int, default=0); ap.add_argument("--device", default="cpu"); ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--ckpt"); ap.add_argument("--b1"); ap.add_argument("--n-tasks", type=int, default=100); ap.add_argument("--inputs"); ap.add_argument("--name", default="pfn25")
    a = ap.parse_args(); {"bank": pfn23.make_bank, "train": pfn23.train, "check": pfn23.check, "eval": pfn23.evaluate}[a.cmd](a)
