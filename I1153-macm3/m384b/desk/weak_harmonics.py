"""#1153 C1'/C3: the p1 harmonic spread of the 16 weak directions saved by jac_diag (diag3020/diag384w16_D3.0200_M384_weak.npz).
Usage: python3 weak_harmonics.py WEAK.npz HP_DIR   (HP_DIR holds near_null.py). Prints per direction: sigma, the share of the vector in
p1 and c0, the 10th percentile, mean and 90th percentile of its p1 harmonic weight, and the share of its p1 weight above each K."""
import sys
import numpy as np
sys.path.insert(0, sys.argv[2])
from near_null import harmonics
a = np.load(sys.argv[1]); S, X, M = a["sigma"], a["X"], 384
Ks = [201, 251, 281, 301, 309, 321, 331, 351, 361]
print("j sigma | norm^2 share p1, c0 | k10 mean k90 of p1 weight | p1 weight share at k > K, K =", Ks)
for j in range(len(S)):
    x = X[:, j]; p, c = x[:M], x[M:2 * M]
    hp = harmonics(p, 1); ks = np.array(list(hp)); w = np.array([hp[k] ** 2 for k in ks]); w /= w.sum()
    cw = np.cumsum(w)
    print(f"{j:2d} {S[j]:.2e} | {p @ p / (x @ x):.3f} {c @ c / (x @ x):.3f} | {ks[np.searchsorted(cw, .1)]} {(ks * w).sum():.0f} "
          f"{ks[np.searchsorted(cw, .9)]} | " + " ".join(f"{w[ks > K].sum():.2f}" for K in Ks))
