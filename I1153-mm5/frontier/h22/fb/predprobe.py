"""read-only: the quadratic predictor of pilot.py (F, R1, R2 -> D 3.010875) against W1's state after call 1, per unknowns' block.
python -I predprobe.py  (from h22/)"""
import sys
sys.path.insert(0, "/Users/nathan/Source/choptuik-1153o/hp"); sys.path.insert(0, "/Users/nathan/Source/choptuik-1153o/hp/i1153")
import numpy as np
from hpkernel.driver import load
import pilot
F = load("F/nh31090625h22_D3.010906_M320.npz"); R1 = load("R1/nh3109375h22_D3.010937_M320_fail.npz")
R2 = load("R2/nh3110h22_D3.0110_M320_fail.npz"); W = load("fb/W1_after_call1_ckpt.npz")
D1, D2, D3 = (float(x[2]["D"]) for x in (F, R1, R2)); print("D", D1, D2, D3)
ph, pl, (a, b) = pilot.extrapolate_quad(F[0], F[1], D1, R1[0], R1[1], D2, R2[0], R2[1], D3, 3.010875)
print("a, b", a, b)
zp = np.asarray(ph, float) + np.asarray(pl, float)
zw = np.asarray(W[0], float) + np.asarray(W[1], float)
zf = np.asarray(F[0], float) + np.asarray(F[1], float)
M, K = 320, 22
def blk(n):
    if n == "centre": return slice(0, 2*M)
    return slice(2*M+4*M*K, len(zp)-1) if n == "hor" else slice(2*M+4*M*n, 2*M+4*M*(n+1))
print("block | copy of F vs W1c1 (= W1's call-1 step) | predictor vs W1c1 | ratio")
cp, pr = zw - zf, zw - zp
for n in ["centre", 0, 3, 6, 7, 8, 12, 20, 21, "hor"]:
    x, y = np.abs(cp[blk(n)]).max(), np.abs(pr[blk(n)]).max()
    print(f"{str(n):7s} {x:.3e} {y:.3e} {y/x:.3e}")
c, p = cp[:-1], pr[:-1]
print("2-norm copy %.4e predictor %.4e ratio %.3e" % (np.linalg.norm(c), np.linalg.norm(p), np.linalg.norm(p)/np.linalg.norm(c)))
print("Delta: predictor %.16g, W1c1 %.16g" % (zp[-1], zw[-1]))
