"""The points at which the statements of review/MustFail1135x.lean are false (#1135, C3 at 0.99, 1 and 1.01 omega_inf).
B's upper end exactly in fractions (consts.py's transcription of DarbouxSigmaB.BHi); the rest r_j/T_{j+1} term by term
in mpmath (check_c3w.py's rest_seq, from check_row16b.py). Exit 0 iff every named statement is false at its point.
Run from lean/scratch1135/c3w/ with the repository venv."""
import sys
from fractions import Fraction as Fr

import mpmath as mp

from consts import BHi, OM0

mp.mp.dps = 30
I = mp.mpc(0, 1)
OMI = 2 * mp.pi / mp.mpf("1.64389375")
R100 = [Fr(4260711, 1000000), Fr(16801147, 5000000), Fr(18655071, 5000000)]
R99 = [Fr(10469367, 2500000), Fr(16617901, 5000000), Fr(579157, 156250)]
R101 = [Fr(10835997, 2500000), Fr(33972403, 10000000), Fr(18778333, 5000000)]
ok = []


def say(name, false, what):
    ok.append(false)
    print("%-18s %s  %s" % (name, "false" if false else "NOT FALSE", what))


def rest_seq(w, N):
    a, b = (1 + I * w) / 2, (2 + I * w) / 2
    am, bm = (1 - I * w) / 2, (2 - I * w) / 2
    Tp, Tm = [mp.mpc(1)], [mp.mpc(1)]
    for l in range(N + 3):
        Tp.append(Tp[-1] * (l + a) * (l + b) / (l + 1))
        Tm.append(Tm[-1] * (l + am) * (l + bm) / (l + 1))
    d1 = {1: [-I * t for t in Tp], -1: [I * t for t in Tm]}
    s = {1: I * w, -1: -I * w}
    s1 = {mu: [(2 * l + 1 + s[mu]) * d1[mu][l] for l in range(N + 3)] for mu in (1, -1)}
    g = {0: [mp.mpc(0)], 2: [mp.mpc(0)]}
    for m in range(1, N + 2):
        g[0].append(mp.fsum(d1[1][i] * d1[-1][m - 1 - i] + d1[-1][i] * d1[1][m - 1 - i] for i in range(m)) / (8 * m))
        g[2].append(mp.fsum(d1[1][i] * d1[1][m - 1 - i] for i in range(m)) / (8 * m))
    chan = ((0, 1), (2, -1))

    def rest(j):
        c = (2 * j + 2 + I * w) / (4 * (j + 1))
        r = c * mp.fsum(g[nu][i] * s1[mu][j - i] for nu, mu in chan for i in range(3, j + 1))
        r += mp.fsum(g[nu][i] * d1[mu][j + 1 - i] for nu, mu in chan for i in range(3, j + 1))
        r += mp.fsum(d1[1][l] * d1[-1][j - l] + d1[-1][l] * d1[1][j - l] for l in range(1, j)) / (8 * (j + 1)) * d1[1][0]
        r += mp.fsum(d1[1][l] * d1[1][j - l] for l in range(1, j)) / (8 * (j + 1)) * d1[-1][0]
        return abs(r / Tp[j + 1])
    return rest


def bhi(OM, R, X):
    return BHi(OM, R[0], R[0] * R[1], R[0] * R[1] * R[2], X)


# r_le_of: w = Omega = 0, m = 0, R = 1/sqrt 8
R = 1 / mp.sqrt(8)
r00 = abs((0 + (1 + I * 0) / 2) * (0 + (2 + I * 0) / 2) / 1)
say("r_le_of", r00 > R and abs(2 * R ** 2 - mp.mpf(1) / 4) < mp.mpf(10) ** -25,
    "r_0(0) = %s > R = %s; closed form 1/4 = 2R^2" % (mp.nstr(r00, 6), mp.nstr(R, 6)))
say("abs_cw", OMI > mp.mpf("3.8"), "omega_inf = %s > 3.8" % mp.nstr(OMI, 8))
v = bhi(Fr(99, 100) * OM0, R99, Fr(1, 800))
say("BHi_99", v > Fr(10545, 100), "BHi(0.99, X = 1/800) = %.6f > 105.45" % float(v))
v = bhi(Fr(101, 100) * OM0, R100, Fr(1, 1600))
say("BHi_100", v > Fr(10980, 100), "BHi(Omega 1.01, R_m of omega_inf, X = 1/1600) = %.6f > 109.80" % float(v))
v = bhi(Fr(101, 100) * OM0, R101, Fr(1, 1600))
say("BHi_101", v > Fr(11431, 100), "BHi(1.01, X = 1/1600) = %.6f > 114.31" % float(v))
v = bhi(OM0, R100, Fr(1, 100))
say("BHi_100_200", v > Fr(11307, 100), "BHi(1, X = 1/100) = %.6f > 113.07" % float(v))

rs = {c: rest_seq(mp.mpf(c) * OMI, 1700) for c in ("0.99", "1", "1.01")}
r1 = rs["1"]
say("rest_sum_of", r1(10) > 0, "J = 1: the bound is C/0 = 0 in Lean; |r_10/T_11| = %s at omega_inf" % mp.nstr(r1(10), 4))
cmax = max(mp.mpf(j) ** 3 * r1(j) for j in range(1, 10))
print("%-18s       (sup_{1 <= j <= 9} j^3 |r_j/T_{j+1}| = %s at omega_inf; j >= 10 by rest_le)" % ("", mp.nstr(cmax, 4)))
v = mp.mpf(1600) ** 4 * r1(1600)
say("C3_of", v > mp.mpf("109.8"), "w = omega_inf, J = j = 1600: j^4 |r_j/T_{j+1}| = %s > C = 109.80" % mp.nstr(v, 6))
S = {c: mp.fsum(rs[c](j) for j in range(1600, 1701)) for c in rs}
b = mp.mpf("109.8") / (2 * mp.mpf(1599) ** 3)
say("rest_tsum_of", S["1"] > b, "w = omega_inf, sum_{1600 <= j <= 1700} = %s > 109.80/(2 1599^3) = %s"
    % (mp.nstr(S["1"], 3), mp.nstr(b, 3)))
v = mp.mpf(1600) ** 4 * rs["0.99"](1600)
say("C3_99", v > mp.mpf("105.45"), "w = 0.99 omega_inf, j = 1600: j^4 |r_j/T_{j+1}| = %s > 105.45" % mp.nstr(v, 6))
v = mp.mpf(1600) ** 3 * r1(1600)
say("C3_100", v > 5, "w = omega_inf, j = 1600: j^3 |r_j/T_{j+1}| = %s > 5" % mp.nstr(v, 5))
v = mp.mpf(1600) ** 3 * rs["1.01"](1600)
say("C3_101", v > 5, "w = 1.01 omega_inf, j = 1600: j^3 |r_j/T_{j+1}| = %s > 5" % mp.nstr(v, 5))
v = mp.mpf(200) ** 4 * r1(200)
say("C3_100_200", v > mp.mpf("113.07"), "w = omega_inf, j = 200: j^4 |r_j/T_{j+1}| = %s > 113.07" % mp.nstr(v, 5))
b = mp.mpf("105.45") / (2 * mp.mpf(1599) ** 3)
say("rest_tsum_99", S["0.99"] > b, "sum_{1600 <= j <= 1700} = %s > 105.45/(2 1599^3) = %s"
    % (mp.nstr(S["0.99"], 3), mp.nstr(b, 3)))
b = mp.mpf("0.01") / (2 * mp.mpf(1599) ** 2)
say("rest_tsum_100", S["1"] > b, "sum_{1600 <= j <= 1700} = %s > 0.01/(2 1599^2) = %s" % (mp.nstr(S["1"], 3), mp.nstr(b, 3)))
say("rest_tsum_101", S["1.01"] > b, "sum_{1600 <= j <= 1700} = %s > 0.01/(2 1599^2) = %s"
    % (mp.nstr(S["1.01"], 3), mp.nstr(b, 3)))
S2 = mp.fsum(r1(j) for j in range(200, 301))
b = mp.mpf("113.07") / (2 * mp.mpf(199) ** 3)
say("rest_tsum_100_200", S2 > b, "sum_{200 <= j <= 300} = %s > 113.07/(2 199^3) = %s" % (mp.nstr(S2, 3), mp.nstr(b, 3)))
print("%d of %d statements false at their points" % (sum(ok), len(ok)))
sys.exit(0 if all(ok) else 1)
