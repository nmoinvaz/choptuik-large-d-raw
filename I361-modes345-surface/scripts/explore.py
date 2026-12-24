#!/usr/bin/env python3
"""explore.py CENTRE J M SHIFT T:B [T:B ...]: condition number of the eigenvalue nearest SHIFT and the 2-norm of the block, under the similarity
h, k at power j and harmonic mu multiplied by T^-j B^-|mu|. Their product times 1.1e-16 is float64's error scale. A scratch diagnostic."""
import sys
import time

import numpy as np
import scipy.linalg as sl

args = sys.argv[1:]
sys.argv = [sys.argv[0]]
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361ms345/solver/inner_conv")
import mode_second as ms

path, J, M, shift = args[0], int(args[1]), int(args[2]), complex(args[3])
F = ms.fields(*ms.load(path))
L, jr, mu = ms.hill(ms.lam_nu(F, J, 2 * M + 4), F["om"], J, M)
Ls, s = ms.scaling(L, J, M, F["rho"]); del L
n = len(Ls); jj = np.tile(np.repeat(np.arange(J + 1), M + 1), 2); am = np.abs(np.tile(np.tile(np.arange(-M, M + 1, 2), J + 1), 2))
for pair in args[4:]:
    t0 = time.time(); T, B = (float(v) for v in pair.split(":")); d = T ** jj * B ** am
    A = Ls * d[None, :]; A /= d[:, None]
    rng = np.random.default_rng(1); x = rng.normal(size=n) + 0j
    for _ in range(12):
        y = A @ x; x = (y.conj() @ A).conj(); norm = np.sqrt(np.linalg.norm(x)); x /= np.linalg.norm(x)
    A[np.diag_indices(n)] -= shift; lu = sl.lu_factor(A, overwrite_a=True); del A
    r = rng.normal(size=n) + 1j * rng.normal(size=n); l = rng.normal(size=n) + 1j * rng.normal(size=n)
    for _ in range(4):
        r = sl.lu_solve(lu, r); g = np.linalg.norm(r); r /= g; l = sl.lu_solve(lu, l, trans=2); l /= np.linalg.norm(l)
    cond = 1 / abs(l.conj() @ r)
    print(f"T {T:g} B {B:g}: condition {cond:.2e}, norm {norm:.1e}, product*eps {cond * norm * 1.1e-16:.1e}  {time.time() - t0:.0f} s", flush=True)
