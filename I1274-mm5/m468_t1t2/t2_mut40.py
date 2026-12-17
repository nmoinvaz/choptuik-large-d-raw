#!/usr/bin/env python3
# m468 supplementary, post hoc (written after the pilot, not registered): is F(z66; D66 + 2^-40) on the smooth line? m460's `mut` vector
# (kt 36, stored plan, z66, D = D66 + 2^-40) against the prediction F(D66) + slope * 2^-40, slope from the m462 vectors at j = +-1 (central difference).
# The rough part at j = +-1 has d6 about 1e-3 (per-evaluation scale d6 / sqrt(924) = 3e-5 in n6.a); the slope estimate carries that noise / (2 * 2^-20) * 2^-40.
import sys, os
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "m462_linescan"))
import lscan
H = os.path.expanduser("~/Source/i1274-scratch")
ld = lambda d, n: lscan.to_int(*(lambda z: (z["fh"], z["fl"]))(np.load(f"{H}/{d}/{n}.npz")))
V0, Vm, Vp = ld("m462_vectors", "k0"), ld("m462_vectors", "f_m1"), ld("m462_vectors", "f_p1")
mut = ld("m460_vectors", "mut")
f0, fm, fp, fx = (lscan.to_float(v) for v in (V0, Vm, Vp, mut))
h = 2.0 ** -20
slope = (fp - fm) / (2 * h)
dD = 2.0 ** -40
pred = f0 + slope * dD
d = fx - pred
print(f"D = D66 + 2^-40 = D66 + {dD:.3e}; max|F(mut)| {np.abs(fx).max():.4e}, max|F(D66)| {np.abs(f0).max():.3e}")
print(f"max|F(mut) - F(D66) - slope 2^-40| {np.abs(d).max():.3e}   (smooth change itself {np.abs(slope * dD).max():.3e})")
print(f"slope noise bound: rough part at j = +-1 about 3e-5 -> {3e-5 / (2 * h) * dD:.2e}")
print("per block: max|mut - pred|, max|F(+1)-F(-1)|/2 and the d6 scale of the line (m462 report.out):")
for n in lscan.FIXED:
    ix = lscan.IDX[n]
    print(f"  {n}: {np.abs(d[ix]).max():.3e}   change {np.abs((slope * dD)[ix]).max():.3e}")
