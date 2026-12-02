"""How far basin.py's kcol mutation is from an exact scaling of K's Delta column by 1 + 1e-3.

  kcolcheck.py K.npz

The mutation multiplies each of the eight double parts by 1.001 in float64. Each product rounds, so the column
moves by about 1e-16 of its size off the exact scaling. Prints the largest such deviation, relative to the column."""
import sys
import numpy as np
from flint import arb, ctx

ctx.prec = 640
K = np.load(sys.argv[1])
JA, B, cols = K["JA"], K["B"], [int(c) for c in K["cols"]]
L = JA.shape[1]
j = L - 1
s = 1 + 1e-3
def col(scale):
    out = []
    for i in range(L):
        v = arb(0)
        for p in range(JA.shape[0]):
            v += arb(float(JA[p, i, j] * scale)) if scale != 1 else arb(float(JA[p, i, j]))
        if j in cols:
            c = cols.index(j)
            for p in range(B.shape[0]):
                v += arb(float(B[p, i, c] * scale)) if scale != 1 else arb(float(B[p, i, c]))
        out.append(v)
    return out
c0, cf = col(1), col(s)
ex = [v * arb(s) for v in c0]
nrm = max(abs(float(v.mid())) for v in c0)
dev = max(abs(float((a - b).mid())) for a, b in zip(cf, ex))
print(f"Delta column {j}: in B's columns {j in cols}; max|col| {nrm:.3e}; float-scaled minus exact 1.001x: "
      f"max {dev:.3e}, relative {dev / nrm:.3e}")
