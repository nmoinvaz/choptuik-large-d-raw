"""diag_cond.py START J M RHO: the condition of nk_point's block (bordered, as inverse() forms it) at the start, under the radial scaling h_j -> T^j h_j and under
repeated row-and-column equilibration: the 1-norm condition estimate, the componentwise (Skeel) condition, and how a block-only step of 1/64 changes the correction."""
import os
import sys
from fractions import Fraction

import numpy as np
import scipy.linalg as sl
from scipy.linalg import lapack

start, J, M, rho = os.path.abspath(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
sys.argv = [sys.argv[0], start, "inf", str(J), str(M), f"--rho={rho}", "--Jc=130", "--Mc=121"]
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361msdd/solver/inner_conv")
import nk_point as N
from flint import arb

say = lambda *v: print(*v, flush=True)
s = N.Point(arb(0), Fraction(rho), J, M, say)
full0, w, Eh = s.load(start)
s.defect([[v.mid() for v in p] for p in s.real(full0)], arb(w).mid(), Eh); s.st.derivative_fields()
mt = N.Matrices(s.st, J, M, max(M + 14, 41), J + 6, 1e-3)
jj, m = mt.cols; n, half = s.n, s.half; p = np.nonzero((jj <= s.J) & (m <= s.M))[0]; K = mt.V[(mt.jr <= s.J) & (abs(mt.mr) <= s.M)]; full = np.zeros((n + 1, n + 1), complex)
g = np.arange(n).reshape(s.J + 1, -1)[:, ::-1].ravel()
for i in p: k = half[(int(jj[i]), int(m[i]))]; k2 = half[(int(jj[i]), -int(m[i]))]; full[:n, k] = -K[:, i]; full[:n, k2] = -K[g, i].conj()
full[:n, n] = -K[:, -1]; full[np.arange(n), np.arange(n)] += 1; full[n, [half[(0, 1)], half[(0, -1)]]] = 1
del K, mt
jr = np.append(np.repeat(np.arange(J + 1), len(s.mo)), 0)


def measure(name, A, dr, dc):
    """A = diag(dr) full diag(dc)"""
    lu, piv = sl.lu_factor(A, check_finite=False)
    anorm = np.abs(A).sum(0).max(); rc = lapack.zgecon(lu, anorm)[0]
    X = sl.lu_solve((lu, piv), np.eye(len(A), dtype=complex), check_finite=False)
    skeel = float((np.abs(X) @ np.abs(A).sum(1)).max())
    say(f"{name:28s} |A|_1 {anorm:.1e}  cond_1 {1 / rc:.2e}  componentwise (Skeel) {skeel:.2e}")
    return X


for T in (1.0, 0.85, 0.7, 0.55, 0.4):
    d = T ** jr.astype(float)
    measure(f"radial T = {T}", full * d[None, :] / d[:, None], 1 / d, d)
dr = np.ones(n + 1); dc = np.ones(n + 1); A = full.copy()
for _ in range(20):
    r = 1 / np.sqrt(np.abs(A).max(1)); c = 1 / np.sqrt(np.abs(A).max(0)); A *= r[:, None]; A *= c[None, :]; dr *= r; dc *= c
measure("equilibrated", A, dr, dc)
