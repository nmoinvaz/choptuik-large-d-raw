"""#1153: per weak direction of a jac_diag _weak.npz: sigma, norm^2 share in p1 and c0, p1 weight 10th/mean/90th percentile harmonic,
and the share of the p1 weight above k 251 and 329. Usage: weak_shares.py WEAK.npz HP_DIR M"""
import sys
import numpy as np
sys.path.insert(0, sys.argv[2])
from near_null import harmonics
a = np.load(sys.argv[1]); S, X, M = a["sigma"], a["X"], int(sys.argv[3])
for j in range(len(S)):
    x = X[:, j]; p, c = x[:M], x[M:2 * M]
    h = harmonics(p, 1); ks = np.array(list(h)); w = np.array([h[k] ** 2 for k in ks]); w /= w.sum(); cw = np.cumsum(w)
    print(f"{j} {S[j]:.2e} | p1 {p @ p / (x @ x):.4f} c0 {c @ c / (x @ x):.4f} | k10 {ks[np.searchsorted(cw, .1)]} mean {(ks * w).sum():.0f} "
          f"k90 {ks[np.searchsorted(cw, .9)]} | above 251: {w[ks > 251].sum():.3f} above 329: {w[ks > 329].sum():.3f}")
