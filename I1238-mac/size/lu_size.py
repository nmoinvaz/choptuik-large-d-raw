"""size the differences between two highm_check.py lu --arrays files (keys M/output/part): per output present in both,
the largest |a - b| over the largest |a| (normwise) and the largest elementwise |a - b| / |a|, with a - b summed part by
part (the leading parts' difference is exact when they are close). usage: lu_size.py OLD.npz NEW.npz"""
import sys
from collections import defaultdict
import numpy as np

def load(p):
    z = np.load(p)
    out = defaultdict(dict)
    for k in z.files:
        M, name, i = k.split("/")
        out[(int(M), name)][int(i)] = z[k]
    return {k: [v[i] for i in sorted(v)] for k, v in out.items()}

a, b = load(sys.argv[1]), load(sys.argv[2])
print(f"{'M':>3} {'output':22s} {'parts':>5} {'n':>7} {'normwise':>10} {'elementwise':>11} {'identical':>9}")
for key in sorted(set(a) & set(b)):
    pa, pb = a[key], b[key]
    same = len(pa) == len(pb) and all(np.array_equal(x, y) for x, y in zip(pa, pb))
    d = np.zeros_like(pa[0], dtype=np.float64)
    for x, y in zip(pa, pb):
        d = d + (x - y)
    top = np.max(np.abs(pa[0])) if pa[0].size else 0.0
    nw = float(np.max(np.abs(d)) / top) if top else float("nan")
    with np.errstate(divide="ignore", invalid="ignore"):
        ew = np.abs(d) / np.abs(pa[0])
    ew = float(np.nanmax(np.where(np.isfinite(ew), ew, np.nan))) if ew.size else float("nan")
    print(f"{key[0]:>3} {key[1]:22s} {len(pa):>5} {pa[0].size:>7} {nw:10.2e} {ew:11.2e} {str(same):>9}")
only = sorted(set(a) ^ set(b))
if only:
    print("in one file only:", only)
