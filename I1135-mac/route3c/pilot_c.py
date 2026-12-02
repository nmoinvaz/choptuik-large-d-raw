"""Pilot for #1135 item 10 (hC): emulate in exact fractions the box check planned for Lean, for the family
lambda = nu of mu = nu: |N(s, u, w)|^2 <= S^2 |D(s, u, w)|^2 on an n_s x n_u grid of [0, 1/3] x [0, 1/2], with
N's real and imaginary parts bounded monomial by monomial (every variable is non-negative) and |D|^2 = 4 prod |f_k|^2
bounded below at the box's corners (each |f_k|^2 is monotone in s u and u w)."""
import sys, time
from fractions import Fraction as Fr

S = Fr(11028, 10000)
W0, W1 = Fr(3822141, 10 ** 6), Fr(3822143, 10 ** 6)        # to be replaced by bounds from pi_gt_d6, pi_lt_d6
# N = Nr + i Ni, monomials (coef, a, b, k) for s^a u^b w^k (from route3_bound.families('0')[nu])
NR = [(-6, 3, 3, 1), (56, 2, 2, 1), (9, 1, 3, 3), (4, 1, 1, 3), (-84, 1, 1, 1), (-12, 0, 2, 3), (16, 0, 0, 1)]
NI = [(8, 3, 2, 2), (4, 3, 2, 0), (13, 2, 3, 2), (-60, 2, 1, 0), (-46, 1, 2, 2), (-8, 1, 0, 2), (56, 1, 0, 0),
      (-2, 0, 3, 4), (24, 0, 1, 2)]


def mono_bounds(P, s0, s1, u0, u1):
    lo = hi = Fr(0)
    for c, a, b, k in P:
        m0 = s0 ** a * u0 ** b * W0 ** k
        m1 = s1 ** a * u1 ** b * W1 ** k
        if c >= 0:
            lo += c * m0; hi += c * m1
        else:
            lo += c * m1; hi += c * m0
    return lo, hi


def den_lower(s0, s1, u0, u1):
    x1, y0 = s1 * u1, u0 * W0                     # su at most x1, uw at least y0
    f1 = y0 ** 2 + 4
    f2 = (2 - x1) ** 2 + y0 ** 2
    f3 = 4 + y0 ** 2                              # (2 + su)^2 >= 4
    f4 = (2 - 2 * x1) ** 2 + y0 ** 2
    f5 = 4 + y0 ** 2
    return 4 * f1 * f2 * f3 * f4 * f5


def run(ns, nu_):
    worst = Fr(0)
    for i in range(ns):
        s0, s1 = Fr(i, 3 * ns), Fr(i + 1, 3 * ns)
        for k in range(nu_):
            u0, u1 = Fr(k, 2 * nu_), Fr(k + 1, 2 * nu_)
            rl, rh = mono_bounds(NR, s0, s1, u0, u1)
            il, ih = mono_bounds(NI, s0, s1, u0, u1)
            n2 = max(rl * rl, rh * rh) + max(il * il, ih * ih)
            d2 = den_lower(s0, s1, u0, u1)
            worst = max(worst, n2 / d2)
    return worst


if __name__ == "__main__":
    for ns, nu_ in [(24, 24), (48, 48), (96, 96), (48, 96), (96, 48)]:
        t = time.time()
        r = run(ns, nu_)
        print("grid %3d x %3d: max |N|/|D| bound %.6f (S = 1.1028), %.1f s" % (ns, nu_, float(r) ** 0.5, time.time() - t))
