#!/usr/bin/env python3
"""#1119: two residuals (ks_resid.py --out) of the same state and ks from two builds: the exact difference of the
parts' sums per entry against the sum's size, and the entries whose parts differ in a bit.

    python3 compare.py OLD.npz NEW.npz
"""
import sys
from fractions import Fraction

import numpy as np

a, b = np.load(sys.argv[1]), np.load(sys.argv[2])
pa = [a[k] for k in sorted(a.files, key=lambda k: int(k.split("_")[1]))]
pb = [b[k] for k in sorted(b.files, key=lambda k: int(k.split("_")[1]))]
assert len(pa) == len(pb) and all(x.shape == y.shape for x, y in zip(pa, pb)), "shapes differ"
n = pa[0].size
bits = sum(any(x.ravel()[i].tobytes() != y.ravel()[i].tobytes() for x, y in zip(pa, pb)) for i in range(n))
dmax, vmax, worst = Fraction(0), Fraction(0), 0
for i in range(n):
    va = sum(Fraction(float(x.ravel()[i])) for x in pa)
    vb = sum(Fraction(float(y.ravel()[i])) for y in pb)
    d = abs(va - vb)
    if d > dmax:
        dmax, worst = d, i
    vmax = max(vmax, abs(va), abs(vb))
def f(x):
    return float(x)
print(f"{sys.argv[2]}: {n} entries, {len(pa)} parts, entries with a bit different {bits}, "
      f"max|new-old| {f(dmax):.3e} (at {worst}), max|F| {f(vmax):.3e}, "
      f"ratio {f(dmax / vmax) if vmax else 0:.3e}, 2^-424 = {2.0**-424:.3e}")
