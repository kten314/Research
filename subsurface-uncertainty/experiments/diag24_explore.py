import json, sys, numpy as np
sys.path.insert(0, '.'); import prior4
from scipy.spatial import cKDTree
def stat(xy, s, k=4):
    t = cKDTree(xy); _, idx = t.query(xy, k + 1); nb = s[idx[:, 1:]]
    a1 = nb.all(1); a0 = (~nb).all(1)
    return (s[a1].mean() if a1.sum() >= 5 else np.nan, (1 - s[a0]).mean() if a0.sum() >= 5 else np.nan, a1.mean())
for ds in ('parihaka', 'f3'):
    e = json.load(open(f'/tmp/pfn20/eval20_{ds}.json')); M, H = e['M'], e['H']
    for f in range(4):
        w = e['wells'][f'n300_f{f}']; xy = np.column_stack([w['il'], w['xl']]) / M; s = np.array(w['cnt']) >= H
        print(ds, f, 'P(S|4 nbrs S)=%.3f P(F|4 nbrs F)=%.3f frac=%.3f' % stat(xy, s))
rng = np.random.default_rng(5); r = []
for _ in int(sys.argv[1]) * [0]:
    T, S = prior4.sample_map(rng); asp = (1.0, 590 / 782); xy = np.column_stack([rng.uniform(0, asp[0], 300), rng.uniform(0, asp[1], 300)])
    ij = np.minimum((xy * 256).astype(int), 255); r.append(stat(xy, S[ij[:, 0], ij[:, 1]]))
r = np.array(r); v = r[:, 0][~np.isnan(r[:, 0])]
print('prior P(S|4S) pct 2.5/25/50/75/97.5:', np.percentile(v, [2.5, 25, 50, 75, 97.5]).round(3), 'n', len(v))
v = r[:, 1][~np.isnan(r[:, 1])]; print('prior P(F|4F):', np.percentile(v, [2.5, 25, 50, 75, 97.5]).round(3))
print("prior frac(4 nbrs S):", np.percentile(r[:, 2], [2.5, 25, 50, 75, 97.5]).round(3), "P(frac>=0.15)=%.3f" % (r[:, 2] >= 0.15).mean())
