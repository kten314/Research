#!/usr/bin/env python3
"""REGISTRY #26: compact text transfer of the C1 export (Kaggle -> local), checksummed lines as #20.

  python experiments/c26_pack.py lines EXPORT26.json            (Kaggle) print 'C<i> <md5[:8]> <chunk>' lines
  python experiments/c26_pack.py rebuild LINES.txt OUT.json      (local) rebuild export26.json from the lines

Payload: a JSON header (run key, n candidates, il0, xl0, R, B) + one byte per candidate P (hex pairs as in the export) and
the block volumes as uint16 little-endian round(100 * v) (0.01 samples/trace; the export itself keeps 0.001).
"""
import base64, hashlib, json, sys
import numpy as np


def lines(path, width=1000):
    e = json.load(open(path)); keys = sorted(e); head, body = [], b""
    for k in keys:
        r = e[k]; v = np.array(r["vol"], float); head.append([k, r["n"], r["il0"], r["xl0"], v.shape[0], v.shape[1]])
        body += bytes.fromhex(r["p8"]) + np.round(v * 100).astype("<u2").tobytes()
    h = json.dumps(head, separators=(",", ":")).encode()
    s = base64.b64encode(len(h).to_bytes(4, "little") + h + body).decode()
    return [f"C{i} {hashlib.md5(s[j:j + width].encode()).hexdigest()[:8]} {s[j:j + width]}" for i, j in enumerate(range(0, len(s), width))]


def rebuild(lines_p, out_p):
    ch = {}
    for l in open(lines_p):
        if l.strip():
            tag, md5, c = l.split(); assert hashlib.md5(c.encode()).hexdigest()[:8] == md5, f"{tag}: checksum mismatch"; ch[int(tag[1:])] = c
    assert sorted(ch) == list(range(len(ch))), "missing lines"
    d = base64.b64decode("".join(ch[i] for i in range(len(ch)))); L = int.from_bytes(d[:4], "little"); head = json.loads(d[4:4 + L]); k = 4 + L; e = {}
    for key, n, il0, xl0, R, B in head:
        p8 = d[k:k + n].hex(); k += n
        v = np.frombuffer(d[k:k + 2 * R * B], "<u2").reshape(R, B) / 100.0; k += 2 * R * B
        e[key] = {"n": n, "il0": il0, "xl0": xl0, "p8": p8, "vol": v.tolist()}
    assert k == len(d); json.dump(e, open(out_p, "w")); print("rebuilt", len(e), "runs")


if __name__ == "__main__":
    if sys.argv[1] == "lines":
        L = lines(sys.argv[2]); print("\n".join(L)); print("NLINES", len(L))
    else:
        rebuild(sys.argv[2], sys.argv[3])
