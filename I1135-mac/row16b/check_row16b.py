"""Independent check of row 16 part B (D_entire.md 6.3-6.4; lean/DSS/DarbouxSigmaB.lean, DarbouxSigmaF.lean,
DarbouxSigmaC.lean) with mpmath and exact sympy arithmetic.

1. The rest r_j/T_{j+1} computed term by term from the sequences (the recursion of exact_sigma.sequences, in mpmath)
   against the Lean bound B(1/j)/j^3 (`rest_le`, B = `Bx` transcribed), on seven omega with omega^2 <= 20 and
   10 <= j <= 200, and at omega_inf to j = 800; B <= 110.3 on x = 1/j, j >= 800, at omega_inf (`C3`).
2. The F sum: sum_{j >= J} F(j) by mpmath's nsum (from j = 2, less the finite sum to J - 1) of _sym_tail's F against the closed form of `hasSum_F`
   (residues r_c = i N(q_c)/(4 P_c) at q_c = c/2 - i omega/2, digamma), J in (2, 3, 10, 200, 800), three omega.
3. G2 = Q1(j-1) - Q1(j), Q1 = (Q(j-1) - Q(j))/phi, Q = G/phi: exact_sigma.sum_rhoG's two passes on _sym_tail's G and
   phi in sympy, against `G2r_eq`'s closed form (i/8) j^10 N2x(i omega, 1/j)/D2(i omega, j), with the rows N2x read
   from DarbouxSigmaC.lean, exactly at 12 rational (j, omega).
4. The finite two-pass identity behind `sbp2_tail`:
   sum_{i<n+2} rho_{J+i} G_{J+i} = rho_{J+n+2}(Q_{J+n+1} + Q1_{J+n+1}) - rho_J Q_J - rho_{J+1} Q1_{J+1}
   + sum_{i<n} rho_{J+2+i} G2_{J+2+i}, and |Q1_j| -> 0.
5. C2: sup_{j >= 802} j^2 |G2_j| <= 1/40 on 41 omega in [3.78, 3.87] (j = 802..2000, 10^4, 10^6, and the limit
   |u^2 + 5u + 7|/(64 omega^2)); the Lean constant (16384 S + PB/802)/(8 * 3.78^2 * DL) <= 1/40; exact_sigma's own
   sup_in_x at omega_inf for the table's J; [3.78, 3.87] contains 0.99 to 1.01 omega_inf.

--mutate=bx (B/50), fpole (q_c = c/2 + i omega/2), row (one N2x coefficient + 1), sbp2 (+rho_{J+1} Q1_{J+1}),
c2 (C2 = 1/50): each must fail. Exit 0 when every check passes, 1 otherwise. Run from lean/scratch1135/r16b/.
"""
import argparse
import os
import random
import re
import sys

import mpmath as mp
import sympy as sp

ap = argparse.ArgumentParser()
ap.add_argument("--mutate", default="", choices=["", "bx", "fpole", "row", "sbp2", "c2"])
mut = ap.parse_args().mutate
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..")
sys.path.insert(0, os.path.join(ROOT, "solver", "proof"))
import exact_sigma  # noqa: E402

mp.mp.dps = 30
fails = []
i_ = mp.mpc(0, 1)


def check(ok, what):
    if not ok:
        fails.append(what)
        print("FAIL", what)


Fs, Gs, phis = exact_sigma._sym_tail()
jj, ww = exact_sigma.jj, exact_sigma.ww


def mlam(expr):
    """lambdify to mpmath with j taken as an mpf: the printed code writes i as Python's 1j, so 1j*j**k with an int j
    is a float complex once j**k passes 2**53"""
    f = sp.lambdify((jj, ww), expr, modules="mpmath")
    return lambda j, w: f(mp.mpf(j), w)


Ff = mlam(Fs)
Gf = mlam(Gs)
phif = mlam(phis)
OMI = 2 * mp.pi / mp.mpf("1.64389375")

# ---------------------------------------------------------------- 1. the rest and C3


def rest_seq(w, N):
    """rest_j/T^+_{j+1} for j <= N, from the sequences (exact_sigma.sequences' recursion)."""
    a, b = (1 + i_ * w) / 2, (2 + i_ * w) / 2
    am, bm = (1 - i_ * w) / 2, (2 - i_ * w) / 2
    Tp, Tm = [mp.mpc(1)], [mp.mpc(1)]
    for l in range(N + 3):
        Tp.append(Tp[-1] * (l + a) * (l + b) / (l + 1))
        Tm.append(Tm[-1] * (l + am) * (l + bm) / (l + 1))
    d1 = {1: [-i_ * t for t in Tp], -1: [i_ * t for t in Tm]}
    s = {1: i_ * w, -1: -i_ * w}
    s1 = {mu: [(2 * l + 1 + s[mu]) * d1[mu][l] for l in range(N + 3)] for mu in (1, -1)}
    g = {0: [mp.mpc(0)], 2: [mp.mpc(0)]}
    for m in range(1, N + 2):
        g[0].append(mp.fsum(d1[1][i] * d1[-1][m - 1 - i] + d1[-1][i] * d1[1][m - 1 - i] for i in range(m)) / (8 * m))
        g[2].append(mp.fsum(d1[1][i] * d1[1][m - 1 - i] for i in range(m)) / (8 * m))
    chan = ((0, 1), (2, -1))

    def rest(j):
        c = (2 * j + 2 + i_ * w) / (4 * (j + 1))
        r = c * mp.fsum(g[nu][i] * s1[mu][j - i] for nu, mu in chan for i in range(3, j + 1))
        r += mp.fsum(g[nu][i] * d1[mu][j + 1 - i] for nu, mu in chan for i in range(3, j + 1))
        r += mp.fsum(d1[1][l] * d1[-1][j - l] + d1[-1][l] * d1[1][j - l] for l in range(1, j)) / (8 * (j + 1)) * d1[1][0]
        r += mp.fsum(d1[1][l] * d1[1][j - l] for l in range(1, j)) / (8 * (j + 1)) * d1[-1][0]
        return r / Tp[j + 1]
    return rest


def tt(w, l):
    p = mp.mpf(1)
    for m in range(l):
        p *= abs((m + (1 + i_ * w) / 2) * (m + (2 + i_ * w) / 2) / (m + 1))
    return p


def invk(x, k):
    p = mp.mpf(1)
    for q in range(k + 1):
        p *= 1 - (q - mp.mpf(1) / 2) * x
    return 1 / p


def Bx(om, t1, t2, t3, x):
    gam = 3 * (2 + t1) / 8
    PA = (gam / 3 * t2 * (2 - 5 * x + om * x) * invk(x, 3) + gam / 4 * (2 + om * x) * (1 - 6 * x) * t3 * invk(x, 4)
          + gam * (5 + om) * t2 * (x * x / (1 - 2 * x)) * invk(x, 3) + gam * (3 + om) * t1 * (x / (1 - x)) * invk(x, 2)
          + gam * (1 + om) * invk(x, 1))
    PB = (gam / 3 * t2 * invk(x, 2) + gam / 4 * t3 * (1 - 5 * x) * invk(x, 3) + gam * t2 * (x / (1 - x)) * invk(x, 2)
          + gam * t1 * invk(x, 1))
    PC = mp.mpf(3) / 8 / (1 + x) * (2 * t1 * invk(x, 1) + (1 - 3 * x) * t2 * invk(x, 2))
    cjx = mp.mpf(1) / 2 + om * x / (4 * (1 + x))
    return (PA * cjx + PB + PC) / (50 if mut == "bx" else 1)


W1 = [mp.mpf("0.3"), mp.mpf(2), mp.mpf("0.99") * OMI, OMI, mp.mpf("1.01") * OMI, mp.mpf("-3.1"), mp.sqrt(20)]
J1 = [10, 11, 12, 15, 20, 30, 50, 100, 150, 200]
worst = mp.mpf(0)
for w in W1:
    rest = rest_seq(w, 200)
    t1, t2, t3 = tt(w, 1), tt(w, 2), tt(w, 3)
    for j in J1:
        lhs = abs(rest(j)) * j ** 3
        B = Bx(abs(w), t1, t2, t3, mp.mpf(1) / j)
        worst = max(worst, lhs / B)
        check(lhs <= B, "1 rest_le, w %s j %d: j^3|r/T| = %s > B = %s" % (mp.nstr(w, 6), j, mp.nstr(lhs, 5), mp.nstr(B, 5)))
print("1 rest_le on %d omega x %d j: max j^3|r_j/T_{j+1}| / B(1/j) = %s" % (len(W1), len(J1), mp.nstr(worst, 4)))
rest = rest_seq(OMI, 800)
t1, t2, t3 = tt(OMI, 1), tt(OMI, 2), tt(OMI, 3)
meas = []
for j in (300, 500, 800):
    lhs = abs(rest(j)) * j ** 3
    meas.append((j, lhs))
    check(lhs <= Bx(OMI, t1, t2, t3, mp.mpf(1) / j), "1 rest_le at omega_inf, j %d" % j)
Bmax = max(Bx(OMI, t1, t2, t3, mp.mpf(k) / (800 * 400)) for k in range(401))
check(Bmax <= mp.mpf("110.3") / (50 if mut == "bx" else 1), "1 C3: max B on [0, 1/800] = %s" % mp.nstr(Bmax, 8))
print("1 omega_inf: j^3|r_j/T_{j+1}| at j = 300, 500, 800: %s; max B on x in [0, 1/800] = %s (C3 = 110.3)" % (
    ", ".join(mp.nstr(v, 4) for _, v in meas), mp.nstr(Bmax, 8)))

# ---------------------------------------------------------------- 2. the F sum


def Nj(w, j):
    return (-8 * (w ** 2 + 2 * i_ * w - 7) * j ** 3 - 4 * i_ * (w ** 3 + 6 * i_ * w ** 2 - 21 * w - 15 * i_) * j ** 2
            + 2 * i_ * (6 * w ** 3 + 19 * i_ * w ** 2 - 28 * w - 2 * i_) * j - w * (w + i_) * (w + 2 * i_) * (2 * w + 3 * i_))


def Fclosed(w, J):
    sgn = 1 if mut == "fpole" else -1
    tot = mp.mpc(0)
    for c, P in ((-2, 24), (-1, -6), (0, 4), (1, -6), (2, 24)):
        q = mp.mpf(c) / 2 + sgn * i_ * w / 2
        r = i_ * Nj(w, q) / (4 * P)
        tot += -r * (mp.digamma(J - q) - mp.digamma(J))
    return tot


mp.mp.dps = 60
for w in (mp.mpf("0.7"), OMI, mp.mpf("1.01") * OMI):
    errs = []
    S2 = mp.nsum(lambda j: Ff(j, w), [2, mp.inf])
    for J in (2, 3, 10, 200, 800):
        direct = S2 - mp.fsum(Ff(j, w) for j in range(2, J))
        cl = Fclosed(w, J)
        errs.append(abs(direct - cl))
        check(abs(direct - cl) < mp.mpf("1e-25") * (1 + abs(direct)), "2 F sum, w %s J %d: %s" % (
            mp.nstr(w, 6), J, mp.nstr(abs(direct - cl), 3)))
    print("2 w %-9s |nsum F - closed form| at J = 2, 3, 10, 200, 800: %s" % (
        mp.nstr(w, 7), ", ".join(mp.nstr(e, 2) for e in errs)))
mp.mp.dps = 30

# ---------------------------------------------------------------- 3. G2 in closed form
src = open(os.path.join(ROOT, "lean", "DSS", "DarbouxSigmaC.lean")).read()
rows_txt = re.search(r"def rowsR : List \(List ℤ\) :=\s*\[(.*?)\]\s*\n\n", src, re.S).group(1)
rowsR = [[int(v) for v in r.split(",")] for r in re.findall(r"\[([-0-9, ]+)\]", rows_txt)]
row0 = [int(v) for v in re.search(r"def row0 : List ℤ := \[([-0-9, ]+)\]", src).group(1).split(",")]
rows = [row0] + rowsR
if mut == "row":
    rows[5][3] += 1
print("3 N2x rows read from DarbouxSigmaC.lean: %d rows, degrees in u %s" % (len(rows), [len(r) - 1 for r in rows]))

Q0 = sp.cancel(sp.together(Gs / phis))
g1 = sp.cancel(sp.together(Q0.subs(jj, jj - 1) - Q0))
Q1s = sp.cancel(sp.together(g1 / phis))
g2 = sp.cancel(sp.together(Q1s.subs(jj, jj - 1) - Q1s))       # exact_sigma.sum_rhoG's g after nsbp = 2
uu, mm, xx = sp.symbols("u m x")
N2x = sum(sum(sp.Integer(c) * uu ** l for l, c in enumerate(r)) * xx ** k for k, r in enumerate(rows))
D2 = (-uu ** 2 * (4 * mm - 5) * (4 * mm - 1) ** 2 * (4 * mm + 3) ** 2
      * sp.prod([2 * mm - uu - c for c in range(7)]))
closed = sp.I / 8 * mm ** 10 * N2x.subs(xx, 1 / mm) / D2
random.seed(1135)
pts = [(sp.Integer(j), sp.Rational(random.randint(-400, 400), random.randint(1, 60))) for j in (4, 5, 9, 17, 33, 802)]
pts += [(sp.Integer(random.randint(4, 3000)), sp.Rational(random.randint(1, 400), random.randint(1, 60))) for _ in range(6)]
nz = 0
for j, w in pts:
    if w == 0:
        continue
    a = g2.subs({jj: j, ww: w})
    b = closed.subs({uu: sp.I * w, mm: j})
    d = sp.simplify(a - b)
    nz += d != 0
    check(d == 0, "3 G2 closed form at j = %s, w = %s: difference %s" % (j, w, d))
print("3 G2 two-pass (sympy, exact) vs (i/8) m^10 N2x(iw, 1/m)/D2: %d of %d points differ" % (nz, len(pts)))

# ---------------------------------------------------------------- 4. the finite two-pass identity
Qf = mlam(Q0)
Q1f = mlam(Q1s)
G2f = mlam(g2)
mp.mp.dps = 60
TOL = mp.mpf("1e-40")
for w in (mp.mpf("0.7"), OMI):
    rho = {}
    r = mp.mpc(1)
    for j in range(0, 1100):
        rho[j] = r
        r *= (j + (1 - i_ * w) / 2) * (j + (2 - i_ * w) / 2) / ((j + (1 + i_ * w) / 2) * (j + (2 + i_ * w) / 2))
    worst = mp.mpf(0)
    for J in (2, 5, 17, 800):
        for n in (0, 1, 7, 60, 250):
            lhs = mp.fsum(rho[J + i] * Gf(J + i, w) for i in range(n + 2))
            s = 1 if mut == "sbp2" else -1
            rhs = (rho[J + n + 2] * (Qf(J + n + 1, w) + Q1f(J + n + 1, w)) - rho[J] * Qf(J, w)
                   + s * rho[J + 1] * Q1f(J + 1, w) + mp.fsum(rho[J + 2 + i] * G2f(J + 2 + i, w) for i in range(n)))
            worst = max(worst, abs(lhs - rhs))
            check(abs(lhs - rhs) < TOL, "4 two-pass identity, w %s J %d n %d: %s" % (mp.nstr(w, 6), J, n,
                                                                                     mp.nstr(abs(lhs - rhs), 3)))
    q1 = abs(Q1f(10 ** 6, w))
    check(q1 < mp.mpf("1e-5"), "4 Q1 -> 0, w %s: |Q1(1e6)| = %s" % (w, q1))
    print("4 w %-9s two-pass identity at J in (2, 5, 17, 800), n in (0, 1, 7, 60, 250): max residual %s; "
          "|Q1(1e6)| = %s" % (mp.nstr(w, 7), mp.nstr(worst, 3), mp.nstr(q1, 4)))

# ---------------------------------------------------------------- 5. C2
mp.mp.dps = 30
C2 = mp.mpf(1) / 50 if mut == "c2" else mp.mpf(1) / 40
WG = [mp.mpf("3.78") + (mp.mpf("3.87") - mp.mpf("3.78")) * k / 40 for k in range(41)]
sup = mp.mpf(0)
for w in WG:
    vals = [j * j * abs(G2f(j, w)) for j in list(range(802, 2001)) + [10 ** 4, 10 ** 6]]
    u = i_ * w
    lim = abs(u ** 2 + 5 * u + 7) / (64 * w ** 2)
    sup = max(sup, max(vals), lim)
    check(max(vals) <= C2 and lim <= C2, "5 C2 at w %s: %s, limit %s" % (mp.nstr(w, 6), mp.nstr(max(vals), 6),
                                                                       mp.nstr(lim, 6)))
print("5 sup of j^2|G2_j| over j = 802..2000, 1e4, 1e6 and the limit, on 41 omega in [3.78, 3.87]: %s (C2 = %s)" % (
    mp.nstr(sup, 6), mp.nstr(C2, 4)))
X = mp.mpf(1) / 802
S, PB = mp.mpf(2093) / 100, mp.mpf(94198211) / 10
DLX = 16 * (4 - 5 * X) * (4 - X) ** 2 * mp.fprod([2 - c * X for c in range(7)])
Wm = mp.mpf(387) / 100
check(S ** 2 >= Wm ** 4 + 11 * Wm ** 2 + 49, "5 S^2 >= W^4 + 11 W^2 + 49")
pabs2 = mp.fsum(mp.fsum(abs(c) * Wm ** l for l, c in enumerate(r)) * X ** (k - 1) for k, r in enumerate(rows) if k >= 1)
check(pabs2 <= PB, "5 PB >= pabs2: %s" % pabs2)
Clean = (16384 * S + X * PB) / (8 * (mp.mpf(189) / 50) ** 2 * DLX)
check(Clean <= C2, "5 Lean constant %s <= C2" % Clean)
print("5 S = 20.93 (needs %s), pabs2 = %s <= PB, Lean constant %s <= 1/40" % (
    mp.nstr(mp.sqrt(Wm ** 4 + 11 * Wm ** 2 + 49), 6), mp.nstr(pabs2, 10), mp.nstr(Clean, 6)))
check(mp.mpf("0.99") * OMI >= mp.mpf(189) / 50 and mp.mpf("1.01") * OMI <= mp.mpf(387) / 100,
      "5 [3.78, 3.87] contains 0.99 .. 1.01 omega_inf")
print("5 0.99 omega_inf = %s, 1.01 omega_inf = %s" % (mp.nstr(mp.mpf("0.99") * OMI, 7), mp.nstr(mp.mpf("1.01") * OMI, 7)))
from flint import acb, arb, ctx  # noqa: E402
ctx.prec = 256
for wf in ("1", "0.99", "1.01"):
    wb = acb(arb(wf) * 2 * arb.pi() / arb("1.64389375"))
    cs = [float(exact_sigma.sup_in_x(g2, 2, wb, J + 2)) for J in (200, 800, 1600)]
    print("5 exact_sigma.sup_in_x(G2, 2, w, J + 2) at w/w_inf = %s, J = 200, 800, 1600: %s" % (
        wf, ", ".join("%.6f" % c for c in cs)))
print("mutate=%s: %d failures" % (mut or "none", len(fails)))
sys.exit(1 if fails else 0)
