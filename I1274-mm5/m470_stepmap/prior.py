#!/usr/bin/env python3
# m470: the numbers registered before the step map runs, from stored vectors only (no kernel).
#  A20   max-norm second difference d2 = F(D66 + 2h) - 2F(D66 + h) + F(D66), h = 2^-20 (m462 vectors k0, f_p1, f_p2; kt 36)
#  c_B   smooth curvature: max-norm d2 at step 2^-15 about D66 (m460 series a: a_m1, k0, a_p1) divided by (2^-15)^2
#  Sigma the d2 scale of the rough part at saturation if it is white: sqrt(6/924) times the m462 d6 (max norm, centre 0, stride 1)
#  S(s)  c_B (2^-s)^2, the smooth d2 expected at step 2^-s;  Su = c_B/2 2^-11 (2^-40)^2, the smooth part of the ulp statistic T
import sys, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "m462_linescan"))
import lscan
H = os.path.expanduser("~/Source/i1274-scratch")
ld = lambda d, n: (lambda z: lscan.to_int(z["fh"], z["fl"]))(np.load(f"{H}/{d}/{n}.npz"))
BLOCKS = ["n6.a", "n7.p", "n6.c", "n7.m", "n7.c", "n8.p", "n8.c", "n5.a"]
SS = (24, 28, 32, 36, 40)
mx = lambda v, b: float(np.abs(lscan.to_float(v)[lscan.IDX[b]]).max())

def prior():
    k0 = ld("m462_vectors", "k0")
    f1, f2 = ld("m462_vectors", "f_p1"), ld("m462_vectors", "f_p2")
    da = ld("m460_vectors", "a_p1") - 2 * ld("m460_vectors", "k0") + ld("m460_vectors", "a_m1")
    V = {j: ld("m462_vectors", "k0" if j == 0 else (f"f_m{-j}" if j < 0 else f"f_p{j}")) for j in range(-17, 18)}
    d6 = lscan.d6_int(V, 0, 1)
    out = {}
    for b in BLOCKS:
        c = mx(da, b) / (2.0 ** -15) ** 2
        out[b] = dict(A20=mx(f2 - 2 * f1 + k0, b), c=c, Sigma=float(np.sqrt(6 / 924)) * float(np.abs(d6[lscan.IDX[b]]).max()),
                      S={s: c * (2.0 ** -s) ** 2 for s in SS}, Su=c / 2 * 2.0 ** -11 * (2.0 ** -40) ** 2)
    return out

if __name__ == "__main__":
    P = prior()
    print(f"{'block':6s} {'A20':>10s} {'c':>10s} {'Sigma':>10s} {'Sigma/S24':>9s} {'Sigma/S28':>9s} {'Sigma/S32':>9s} {'Su':>10s}   S(24) S(28) S(32) S(36) S(40)")
    for b in BLOCKS:
        p = P[b]
        print(f"{b:6s} {p['A20']:10.3e} {p['c']:10.3e} {p['Sigma']:10.3e} {p['Sigma']/p['S'][24]:9.2e} {p['Sigma']/p['S'][28]:9.2e} {p['Sigma']/p['S'][32]:9.2e} {p['Su']:10.3e}   "
              + " ".join(f"{p['S'][s]:.2e}" for s in SS))
