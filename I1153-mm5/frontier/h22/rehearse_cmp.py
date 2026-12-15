#!/usr/bin/env python3
"""rehearse_cmp.py BUILT.npz CONVERGED.npz COPY.npz : distance of a built start and of the copy start to the converged state (unknowns hi + lo)."""
import sys
import numpy as np
from hpkernel.driver import load

def z(p):
    h, l, m = load(p)
    return np.asarray(h, float) + np.asarray(l, float), np.asarray(h, float)[-1], np.asarray(l, float)[-1]

zb, db, lb = z(sys.argv[1]); zc, dc, lc = z(sys.argv[2]); zk, dk, lk = z(sys.argv[3])
for name, a, da, la in (("built", zb, db, lb), ("copy", zk, dk, lk)):
    d = a[:-1] - zc[:-1]
    print(f"{name}: max|dz| {np.abs(d).max():.3e}  2-norm {np.linalg.norm(d):.3e}  |dDelta| {abs((da + la) - (dc + lc)):.3e}")
