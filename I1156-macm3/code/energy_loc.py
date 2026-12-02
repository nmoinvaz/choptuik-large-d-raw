#!/usr/bin/env python3
"""#1156: where ell_collapse.py's linear vacuum operator produces energy.

    python3 energy_loc.py MATTER_DIR OUT.csv D DX [--eps=0.5]

The (X, Pt) block of the operator of spec_op.py (chi decouples at l = 0: no right-hand side reads it). In the interior,
centered X_t = (Pt_{i+1} - Pt_{i-1}) / (r_{i+1} - r_{i-1}) and Evans Pt_t conserve E = sum u_i X_i^2 + v_i Pt_i^2 with
u_i = r_i^N (r_{i+1} - r_{i-1}) and v_i = (r_{i+1}^(N+1) - r_{i-1}^(N+1)) / (N+1) (v_0 = r_1^(N+1) / (N+1)), N = D - 2:
the scaled operator B = W^(1/2) A W^(-1/2) is skew there. Its symmetric part S = (B + B^T)/2 is nonzero only where the
scheme is not energy-neutral (the centre closure, the outer condition, the dissipation). Writes per grid point the
largest |S_ij| over its row in X and in Pt, and prints the largest eigenvalue of S (a bound on E's growth rate), the
largest Re lambda of A, and the rows of the largest |S_ij|. Check (exit 1 on failure): with --eps=0, S vanishes to
1e-8 of max|B| on the rows 5 <= i <= points - 6 (the interior identity above; it fails if the weights are wrong).
"""
import csv
import sys

import numpy as np

sys.path.insert(0, sys.argv[1])
import ell_collapse as ec  # noqa: E402

out, D, dx = sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
eps = float(next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--eps=")), "0.5"))
n = D - 2.0
r = ec.make_grid(dx, 0.05, 30.0)
P = r.shape[0]
with np.errstate(divide="ignore"):
    pw = np.stack([r ** (n - 1), r ** (-1.0), r ** (n - 2), r ** (-2.0), r ** n, r ** (n + 1)])
pw[:, 0][~np.isfinite(pw[:, 0])] = 0.0
one = np.ones(P)
idx = list(range(1, P)) + list(range(P, 2 * P))  # X_1..X_{P-1}, Pt_0..Pt_{P-1} in the (X, Pt) state
A = np.zeros((len(idx), len(idx)))
dchi, dX, dPt = np.zeros(P), np.zeros(P), np.zeros(P)
for col, j in enumerate(idx):
    X, Pt = np.zeros(P), np.zeros(P)
    if j < P:
        X[j] = 1.0
    else:
        Pt[j - P] = 1.0
    ec.compute_rhs(r, np.zeros(P), X, Pt, one, one, n, 0, 0.0, dchi, dX, dPt, eps, pw)
    A[:, col] = np.concatenate([dX[1:], dPt])
# log weights
lr = np.log(np.where(r > 0, r, 1.0))
logu = n * lr[1:P - 1] + np.log(r[2:] - r[:-2])
logu = np.append(logu, n * lr[P - 1] + np.log(2 * (r[P - 1] - r[P - 2])))  # last X: one-sided width (outer point)
def logdiff_pow(hi, lo, p):  # log(hi^p - lo^p), hi > lo >= 0
    return p * np.log(hi) + np.log1p(-np.exp(p * (np.log(np.maximum(lo, 1e-300)) - np.log(hi))))
logv = np.empty(P)
logv[0] = (n + 1) * lr[1] - np.log(n + 1)
logv[1:P - 1] = logdiff_pow(r[2:], r[:-2], n + 1) - np.log(n + 1)
logv[P - 1] = logdiff_pow(r[P - 1], r[P - 2], n + 1) - np.log(n + 1)
logw = np.concatenate([logu, logv])
B = A * np.exp(0.5 * (logw[:, None] - logw[None, :]))
Sy = 0.5 * (B + B.T)
lamS = np.linalg.eigvalsh(Sy)
lamA = np.linalg.eigvals(A)
rowmax = np.abs(Sy).max(axis=1)
nx = P - 1
rows = []
for i in range(P):
    sx = rowmax[i - 1] if i >= 1 else 0.0
    rows.append(dict(i=i, r=f"{r[i]:.4e}", S_row_X=f"{sx:.3e}", S_row_Pt=f"{rowmax[nx + i]:.3e}"))
with open(out, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
top = np.argsort(-np.abs(Sy).ravel())[:8]
print(f"D {D} dx {dx} eps {eps}: max eig S {lamS.max():.4e}, max Re lambda(A) {lamA.real.max():.4e}, max|B| {np.abs(B).max():.3e}")
for t in top:
    a, b = divmod(t, len(idx))
    name = lambda k: f"X{k + 1}" if k < nx else f"Pt{k - nx}"
    print(f"  S[{name(a)}, {name(b)}] = {Sy[a, b]:+.4e}")
inner = slice(5, nx - 5)
interior = np.abs(Sy[inner, :]).max() if eps == 0 else 0.0
inner_pt = np.abs(Sy[nx + 5:nx + P - 5, :]).max() if eps == 0 else 0.0
ok = eps != 0 or max(interior, inner_pt) <= 1e-8 * np.abs(B).max()
if eps == 0:
    print(f"interior |S| max: X rows {interior:.3e}, Pt rows {inner_pt:.3e} (bar {1e-8 * np.abs(B).max():.3e})",
          "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
