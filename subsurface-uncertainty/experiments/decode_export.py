#!/usr/bin/env python3
"""Decode the compact export lines (one JSON per run: levels + one char per candidate + md5 of the p list) and check
each run's checksum. Usage: python decode_export.py ENC.txt OUT.json"""
import hashlib, json, sys
D = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
out, bad = {}, []
for line in open(sys.argv[1]):
    line = line.strip()
    if not line: continue
    o = json.loads(line); p = [o["lv"][D.index(c)] for c in o["s"]]
    ok = len(p) == o["n"] and hashlib.md5(json.dumps(p).encode()).hexdigest()[:8] == o["h"]
    if not ok: bad.append(o["k"]); continue
    rec = {"n": o["n"], "p": p}
    if o.get("x0") is not None: rec.update(il0=o["c0"], xl0=o["x0"])
    else: rec["ci0"] = o["c0"]
    if "v" in o: rec["vol"] = [[x / 10 for x in r] for r in o["v"]]; rec["voxel_brier"] = o["vb"]
    out[o["k"]] = rec
json.dump(out, open(sys.argv[2], "w"))
print(len(out), "runs ok;", "BAD:", bad)
