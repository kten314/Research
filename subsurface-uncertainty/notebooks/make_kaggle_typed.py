"""Build the single-cell script that is typed into a Kaggle notebook, from unet_ensemble.py.

usage: python make_kaggle_typed.py OUT.py "title line" NAME=VALUE ...
Drops the markdown header and cell markers, sets the given settings (whole-line replacement of `NAME = ...` in the
settings cell, keeping its comment), and puts a SOURCE CHECK line first: the run prints the sha256 of the cell as
typed, which must equal the value printed here (so a typing error cannot go unnoticed).
"""
import hashlib, re, sys
from pathlib import Path

src = Path(__file__).with_name("unet_ensemble.py").read_text().split("\n")
out, title, sets = sys.argv[1], sys.argv[2], dict(a.split("=", 1) for a in sys.argv[3:])
start = next(i for i, l in enumerate(src) if l.startswith("# ---------------------------------------------------------------- settings"))
body = [l for l in src[start:] if l.strip() != "# %%"]
for k, v in sets.items():
    hits = [i for i, l in enumerate(body[:60]) if re.match(rf"{k}\s*=", l)]   # the settings cell only
    assert len(hits) == 1, (k, hits)
    l = body[hits[0]]; cm = l.find("#")
    new = f"{k} = {v}"
    body[hits[0]] = (new.ljust(cm) + l[cm:]) if cm > 0 and len(new) < cm else new + ("  " + l[cm:] if cm > 0 else "")
text = "\n".join([f"# {title}. Source: phase1/notebooks/unet_ensemble.py"] + body).rstrip()
check = ('import hashlib; print("SOURCE CHECK", hashlib.sha256(_ih[-1].split(chr(10), 1)[1].rstrip().encode()).hexdigest()[:12] '
         'if "_ih" in globals() else "n/a")')
Path(out).write_text(check + "\n" + text + "\n")
print("expected SOURCE CHECK", hashlib.sha256(text.encode()).hexdigest()[:12], "|", len(check) + 1 + len(text), "chars")
