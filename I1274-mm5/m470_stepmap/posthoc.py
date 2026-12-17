#!/usr/bin/env python3
"""m470 post hoc numbers (not registered): A/h^2 per step and block, the rough part's second derivative, the ulp ratio, a single-sinusoid solve. Stored vectors only."""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, HERE + "/../m462_linescan")
import lscan, prior as PR, stepmap as SM
H = os.path.expanduser("~/Source/i1274-scratch")
ld = lambda d, n: (lambda z: lscan.to_int(z["fh"], z["fl"]))(np.load(f"{d}/{n}.npz"))
V = {f"s{s}_{k}": ld(SM.VEC, f"s{s}_{k}") for s in SM.SS for k in (1, 2)}; V["u51"] = ld(SM.VEC, "u51"); k0 = ld(H + "/m462_vectors", "k0")
Pn = PR.prior()
print("A(s) / h^2 per block (units 1e8; c_B from 2^-15 in the last column), then max|d2| over blocks of the largest entry's index")
for b in SM.ROUGH + SM.SMOOTHB:
    row = []
    for s in SM.SS:
        d2 = lscan.to_float(V[f"s{s}_2"] - 2 * V[f"s{s}_1"] + k0)[lscan.IDX[b]]
        row.append(float(np.abs(d2).max()) * 4.0 ** s / 1e8)
    print(f"  {b}: " + " ".join(f"{x:10.5f}" for x in row) + f"   c_B {Pn[b]['c'] / 1e8:10.5f}   spread (max-min)/min over s = 28..40: {(max(row[1:]) - min(row[1:])) / min(row[1:]):.2e}")
A = {s: float(np.abs(lscan.to_float(V[f"s{s}_2"] - 2 * V[f"s{s}_1"] + k0)[lscan.IDX['n6.a']]).max()) for s in SM.SS}
rpp = {s: A[s] * 4.0 ** s - Pn["n6.a"]["c"] for s in SM.SS}
print("n6.a second derivative of the rough part, A/h^2 - c_B:", {s: f"{rpp[s]:.4e}" for s in SM.SS})
T = float(np.abs(lscan.to_float(2048 * V["u51"] - V["s40_1"])[lscan.IDX["n6.a"]]).max()) / 2048
pred = A[40] / 4096
print(f"n6.a ulp: T {T:.4e}, A(40)/4096 {pred:.4e}, T / pred {T / pred:.5f}; pred - T {pred - T:.2e}")
# per-entry exponent: how many of the 320 n6.a entries have |d2(40)|/|d2(36)| within 16^-2 * (1 +- 5%)
for b in SM.ROUGH:
    i = lscan.IDX[b]; x36 = np.abs(lscan.to_float(V["s36_2"] - 2 * V["s36_1"] + k0)[i]); x40 = np.abs(lscan.to_float(V["s40_2"] - 2 * V["s40_1"] + k0)[i])
    m = x36 > 0.01 * x36.max(); r = x40[m] / x36[m] * 256
    print(f"  {b}: entries above 1% of the block max at s36: {int(m.sum())} of {x36.size}; ratio d2(40)*256/d2(36): min {r.min():.4f} median {np.median(r):.4f} max {r.max():.4f}")
# single-sinusoid solve from n6.a e(24->28): 2(1-cos x)/x^2 = (A24/A28)/256 (model-dependent)
q = A[24] / A[28] / 256
lo, hi = 0.01, math.pi
for _ in range(200):
    mid = 0.5 * (lo + hi); f = 2 * (1 - math.cos(mid)) / mid ** 2
    lo, hi = (mid, hi) if f > q else (lo, mid)
x = 0.5 * (lo + hi); w = x / 2.0 ** -24
print(f"single-sinusoid model: (A24/A28)/256 = {q:.4f} -> omega h24 = {x:.3f}, omega = {w:.3e}, period 2 pi/omega = {2 * math.pi / w:.3e}, amplitude r''/omega^2 = {rpp[40] / w ** 2:.3e}")
