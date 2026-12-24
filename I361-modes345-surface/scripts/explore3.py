#!/usr/bin/env python3
"""explore3.py CENTRE J M T SHIFT ...: for the eigenvalue nearest each SHIFT of the block with directly convolved fields, the normwise and the
componentwise (|l|^T |A| |r| / |l^H r|, which no diagonal similarity changes) condition numbers times 2^-53. A scratch diagnostic."""
import sys

import numpy as np
import scipy.linalg as sl

args = sys.argv[1:]
sys.argv = [sys.argv[0]]
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361ms345/solver/inner_conv")
import mode_second as ms

exec(open("explore2.py").read().split("fft = ms.mul2")[1].split("path, J, M")[0])
ms.mul2 = direct
path, J, M, T = args[0], int(args[1]), int(args[2]), float(args[3])
F = ms.fields(*ms.load(path)); L, jr, mu = ms.hill(ms.lam_nu(F, J, 2 * M + 4), F["om"], J, M); Ls, s = ms.scaling(L, J, M, F["rho"]); del L
d = T ** np.tile(np.repeat(np.arange(J + 1), M + 1), 2); Ls *= d[None, :]; Ls /= d[:, None]
n = len(Ls); rng = np.random.default_rng(1)
for shift in (complex(a) for a in args[4:]):
    A = Ls.copy(); A[np.diag_indices(n)] -= shift; lu = sl.lu_factor(A, overwrite_a=True); del A
    r = rng.normal(size=n) + 1j * rng.normal(size=n); l = rng.normal(size=n) + 1j * rng.normal(size=n)
    for _ in range(4):
        r = sl.lu_solve(lu, r); r /= np.linalg.norm(r); l = sl.lu_solve(lu, l, trans=2); l /= np.linalg.norm(l)
    lr = abs(l.conj() @ r)
    comp = float(sum(np.abs(l[i:i + 500]) @ (np.abs(Ls[i:i + 500]) @ np.abs(r)) for i in range(0, n, 500)) / lr)
    print(f"shift {shift}: normwise {1 / lr:.1e}, componentwise {comp:.1e}; times 2^-53: {comp * 2.0 ** -53:.1e}", flush=True)
