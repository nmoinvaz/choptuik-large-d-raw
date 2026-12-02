"""Points at which the MustFail1135w statements are false (the numbers their docstrings quote). Run from
lean/scratch1135/rj/ with the repository venv. The definitions are rj_check.py's transcriptions of
DSS/Route3Interior.lean, DSS/Route3Tail.lean and DSS/DarbouxSigmaB.lean."""
import mpmath as mp

import rj_check as rj

mp.mp.dps = 40
W = rj.WPHYS
t, T, invk = rj.t, rj.T, rj.invk


def gam(t1):
    return 3 * (2 + t1) / 8


def PA(om, t1, t2, t3, x):
    g = gam(t1)
    return (g / 3 * t2 * (2 - 5 * x + om * x) * invk(x, 3) + g / 4 * (2 + om * x) * (1 - 6 * x) * t3 * invk(x, 4)
            + g * (5 + om) * t2 * (x * x / (1 - 2 * x)) * invk(x, 3) + g * (3 + om) * t1 * (x / (1 - x)) * invk(x, 2)
            + g * (1 + om) * invk(x, 1))


def PB(t1, t2, t3, x):
    g = gam(t1)
    return (g / 3 * t2 * invk(x, 2) + g / 4 * t3 * (1 - 5 * x) * invk(x, 3) + g * t2 * (x / (1 - x)) * invk(x, 2)
            + g * t1 * invk(x, 1))


def PC(t1, t2, x):
    return mp.mpf(3) / 8 / (1 + x) * (2 * t1 * invk(x, 1) + (1 - 3 * x) * t2 * invk(x, 2))


z = mp.mpf(0)
print("t_prod_le_k, w 0, k 1, l 2, n 4: t2 t2 = %s, t1 t3 = %s" % (t(z, 2) ** 2, t(z, 1) * t(z, 3)))
print("lapse, w 0, n 1: sum = %s, (1 + t1) t1 = %s" % (2 * t(z, 0) * t(z, 1), (1 + t(z, 1)) * t(z, 1)))
print("t_le_ratio, w 0, j 2, k 0: t2 = %s, t3 (1/2)^2 iv(1/2, 0) = %s" % (t(z, 2), t(z, 3) / 4 * invk(mp.mpf(1) / 2, 0)))
g0 = gam(t(z, 1))
print("piece, w 0, i 1, l 0, L B1 B2 1: lhs = %s, rhs/2 = %s; piece' rhs/4 = %s" % (g0, g0 / 2, g0 / 4))
x = mp.mpf(1) / 10
t1, t2, t3, t11 = t(z, 1), t(z, 2), t(z, 3), t(z, 11)
sA = mp.fsum(g0 * t(z, i - 1) / i * (2 * (10 - i) + 1) * t(z, 10 - i) for i in range(3, 11))
sB = mp.fsum(g0 * t(z, i - 1) / i * t(z, 11 - i) for i in range(3, 11))
sC = mp.mpf(3) / (8 * 11) * mp.fsum(t(z, l) * t(z, 10 - l) for l in range(1, 10))
print("sumA, w 0, Om 0, j 10: lhs = %s, t11 x^30 PA = %s" % (mp.nstr(sA, 6), mp.nstr(t11 * x ** 30 * PA(0, t1, t2, t3, x), 6)))
print("sumB, w 0, j 10: lhs = %s, t11 x^30 PB = %s" % (mp.nstr(sB, 6), mp.nstr(t11 * x ** 30 * PB(t1, t2, t3, x), 6)))
print("sumC, w 0, j 10: lhs = %s, t11 x^30 PC = %s" % (mp.nstr(sC, 6), mp.nstr(t11 * x ** 30 * PC(t1, t2, x), 6)))
uz = lambda l: mp.mpc(t(z, l))                                # noqa: E731
print("norm_lapG_le, w 0, m 2, u = v = t: |g_2| = %s, gam t1/2/4 = %s" % (abs(rj.lapG(uz, uz, 2)), g0 * t1 / 2 / 4))
bi = rj.bI(mp.mpf(10) ** 6, z, z, uz, uz, uz, 10)
bnd = t11 * x ** 3 * (0 * PA(0, t1, t2, t3, x) + PB(t1, t2, t3, x) + PC(t1, t2, x)) / 3
print("norm_bI_le, w 0, lr 0, nu 0, j 10, u = v = z = t, c 1e6, cb 0: |bI| = %s, bound = %s" % (
    mp.nstr(abs(bi), 6), mp.nstr(bnd, 6)))
cb = (2 + 2 * x) / (4 * (1 + x))
lhs = x ** 3 * (cb * PA(0, t1, t2, t3, x) + PB(t1, t2, t3, x) + PC(t1, t2, x)) / 3
print("arith, nu 1, w 0, j 10: lhs = %s, CrTot(1, 2, 0) nu x^2 = %s" % (
    mp.nstr(lhs, 6), mp.nstr(rj.CrTot(1, 2, 0, t1, t2, t3, x) * x ** 2, 6)))
Q = (gam(1) / 3 * invk(x, 3) + 3 * gam(1) / 3 / 4 * invk(x, 4) * (1 - 6 * x) + 3 * gam(1) / 3 * x / (1 - 2 * x) * invk(x, 3)
     + 3 * gam(1) / 3 / (1 - x) * invk(x, 2))
print("PA_le, t1 t2 t3 1, x 1/10, Om 1, L 0: rhs - PA = (L - Om x) Q = %s" % mp.nstr(-x * Q, 6))
print("rint_le, w 1, nu mu 3, j 10, p 1: |r_j| = %s" % mp.nstr(abs(rj.rint(mp.mpf(1), 3, 3, 1, 10)), 6))
for mu in (1, 3, 5):
    print("rint at w_phys, nu 3, mu %d, j 10, p 1: |r_j| = %s" % (mu, mp.nstr(abs(rj.rint(W, 3, mu, 1, 10)), 6)))
o = mp.mpf(1)
rhs = 3 * ((2 + o) / 8 / 3 * o * (2 - 5 * x) * invk(x, 3) + (2 + o) / 8 / 4 * o * 2 * (1 - 6 * x) * invk(x, 4)
           + (2 + o) / 8 * o * 5 * x * x / (1 - 2 * x) * invk(x, 3) + (2 + o) / 8 * o * 3 * x / (1 - x) * invk(x, 2)
           + (2 + o) / 8 * 2 * invk(x, 1))
print("PA_le, direct: rhs - PA(1, 1, 1, 1, 1/10) = %s" % mp.nstr(rhs - PA(1, o, o, o, x), 6))
