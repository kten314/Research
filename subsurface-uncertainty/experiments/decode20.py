#!/usr/bin/env python3
"""REGISTRY #20: rebuild a PFN export from the compact text printed on Kaggle.

On Kaggle each survey's export (runs in sorted key order, candidates in scoring.py order) is packed as one byte per
candidate, round(255 * p), base64-encoded and printed in numbered lines "L<i> <md5[:8]> <chunk>". The rounding changes
P by at most 0.002 (disclosed with the result). Candidate counts and first positions come from the local inputs.
Usage: python experiments/decode20.py LINES.txt INPUTS.json NAME OUT.json
"""
import base64, hashlib, json, sys
import numpy as np

lines_p, inp_p, name, out_p = sys.argv[1:5]
chunks = {}
for l in open(lines_p):
    if not l.strip():
        continue
    tag, md5, chunk = l.split()
    assert hashlib.md5(chunk.encode()).hexdigest()[:8] == md5, f"{tag}: checksum mismatch"
    chunks[int(tag[1:])] = chunk
assert sorted(chunks) == list(range(len(chunks))), "missing lines"
blob = np.frombuffer(base64.b64decode("".join(chunks[i] for i in range(len(chunks)))), np.uint8)
inp = json.load(open(inp_p)); exp = {}; k = 0
for key in sorted(inp["wells"]):
    c = inp["folds"][key.split("_f")[1]]; n = len(c["c_il"])
    exp[f"{name}_{key}"] = {"n": n, "il0": c["c_il"][0], "xl0": c["c_xl"][0], "p": (blob[k:k + n] / 255.0).round(5).tolist()}; k += n
assert k == len(blob), (k, len(blob))
json.dump(exp, open(out_p, "w")); print("decoded", len(exp), "runs,", k, "candidates")
