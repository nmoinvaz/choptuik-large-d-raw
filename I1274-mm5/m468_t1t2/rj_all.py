#!/usr/bin/env python3
# m468 supplementary (post hoc): R_j = F36_j - F48_j max norm per block over ALL 41 j and ctl, with the F36 max of the same j.
import sys, os
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "m462_linescan"))
import lscan, dscan
H = os.path.expanduser("~/Source/i1274-scratch")
def ld(d, n):
    z = np.load(f"{H}/{d}/{n}.npz"); return lscan.to_int(z["fh"], z["fl"])
names = ["ctl"] + [("k0" if j == 0 else (f"f_m{-j}" if j < 0 else f"f_p{j}")) for j in range(-20, 21)]
blocks = ["n6.a", "n6.c", "n7.p", "n7.m", "n7.c", "n8.p", "n8.c", "n5.a"]
worstR = {b: 0.0 for b in blocks}; worstj = {b: None for b in blocks}; minF = {b: 1e99 for b in blocks}
allR = 0.0
for n in names:
    a, b = ld("m462_vectors", n), ld("m468_vectors", n)
    R = lscan.to_float(a - b); F = lscan.to_float(a)
    allR = max(allR, float(np.abs(R).max()))
    for k in blocks:
        ix = lscan.IDX[k]; r = float(np.abs(R[ix]).max())
        if r > worstR[k]: worstR[k], worstj[k] = r, n
        minF[k] = min(minF[k], float(np.abs(F[ix]).max()))
print(f"42 vectors; max |R| over every entry, every vector: {allR:.3e}")
print("block   max_j|R|   at     (rough part there: d6 of F36 at j = 0, m462 report.out)")
for k in blocks: print(f"{k:6s} {worstR[k]:9.3e}  {worstj[k]}")
