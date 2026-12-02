"""Diagnosis of part 4's first failure (check_first.log): |complex F1 - real F1| against |F1| and cond(A), cond(B).
Runs parts 1-3 of check_b2real.py first, so that part 4 draws the same Y from the same generator."""
import sys
sys.argv = ["check_b2real.py"]
import numpy as np
full = open("check_b2real.py").read()
head, tail = full.split("# ---- part 4")
exec(head)
exec("# ---- part 4" + tail.split("worst_real, worst_lin")[0])
for M in (1, 3, 5, 7):
    od, ev = harm(M)
    nreal = 2 * len(rbasis(od)) + 2 * len(rbasis(ev))
    for n_, x, w in ((3.0, 0.8, 1.7), (40.0, 2.2, -0.6), (7.5, -1.4, 3.1)):
        Yr = rng.normal(size=nreal) * 0.4
        Yr[2 * len(rbasis(od))] += 1
        Yr[2 * len(rbasis(od)) + len(rbasis(ev))] += 1.5
        Y = to_c(M, Yr)
        th = grid(M)
        F = F1_c(M, x, Y)
        d = np.abs(F - to_c(M, F1_real(M, x, Yr))).max()
        no = len(od)
        Cm = cop(cfield(Y[-len(ev):], ev, th), od, th)
        cA = np.linalg.cond(x ** 2 * np.eye(no) - x * Cm)
        cB = np.linalg.cond(x ** 2 * np.eye(no) + x * Cm)
        R1 = np.abs(rhs_c(M, 1, x, 0.7, Y)).max()
        print("M %d x %5.2f  max|F1| %.3e  max|rhs(n=1)| %.3e  |diff| %.3e  rel %.3e  cond A %.3e  cond B %.3e"
              % (M, x, np.abs(F).max(), R1, d, d / np.abs(F).max(), cA, cB))
