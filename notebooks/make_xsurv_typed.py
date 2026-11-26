#!/usr/bin/env python3
"""Build the single Kaggle cell for REGISTRY #17: xsurv.py with synthetic_lab2.py, the F3 well hashes and the
minimal F3 config inlined, and a SOURCE CHECK first line. Usage: python make_xsurv_typed.py OUT.py WELLS_HASHES CFG"""
import hashlib, json, sys
from pathlib import Path
here = Path(__file__).parent
out, wells_txt, cfg = sys.argv[1], sys.argv[2], sys.argv[3]
gen = (here.parent / "synthetic_lab2.py").read_text()
assert "'''" not in gen
wells = {l.split()[0]: l.split()[1] for l in open(wells_txt) if l.strip()}
src = (here / "xsurv.py").read_text().replace("__F3_WELLS__", json.dumps(wells)).replace("__F3_TOML__", repr(Path(cfg).read_text()))
lines = src.split("\n")
k = next(i for i, l in enumerate(lines) if l.startswith("# ----") and "settings" in l)
body = "\n".join(lines[:k] + ["GEN_SRC = r'''" + gen + "'''"] + lines[k:]).rstrip() + "\n"
head = 'import hashlib; print("SOURCE CHECK", hashlib.sha256(_ih[-1].split(chr(10), 1)[1].rstrip().encode()).hexdigest()[:12] if "_ih" in globals() else "n/a")'
Path(out).write_text(head + "\n" + body)
print("SOURCE CHECK", hashlib.sha256(body.rstrip().encode()).hexdigest()[:12], f"({len(head + body)} chars)")
