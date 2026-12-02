"""#1135 item 1: independent check of lean/DSS/DarbouxSigmaBw.lean (C3 at 0.99, 1.00 and 1.01 omega_inf).

1. Omega = c * 3.8221364 >= c * omega_inf (mpmath), and R_m^2 >= r_m^2's closed form at Omega exactly (fractions), and
   R_m >= r_m at c * omega_inf (mpmath), m = 0, 1, 2, for the R_m of the Lean file (read from it).
2. BHi(Omega, R0, R0 R1, R0 R1 R2, 1/J) <= C exactly (fractions), and C <= exact_sigma.remainder_sup(c omega_inf, J), the
   arb value the sigma_1 enclosures of D_entire 6.5 use, for the four (c, J) rows; the constants C are read from the
   Lean file. Also DarbouxSigmaB's C3 = 110.3 (J >= 800) <= remainder_sup(omega_inf, 800), the fifth row.
3. j^3 |r_j/T_{j+1}| <= C at c * omega_inf for sampled j >= J, with r_j computed term by term from the sequences
   (rest_seq, copied from check_row16b.py: exact_sigma.sequences' recursion in mpmath).

Shared with the Lean proof: the transcribed BHi (consts.py) and the closed form of r_m^2. remainder_sup shares B's
formula, not its evaluation (one arb ball over [0, 1/J] against the factor-wise rational upper end). Check 3 shares
nothing with the Lean file but the definition of the rest.

    python3 check_c3w.py                  exit 0 iff 1-3 pass
    python3 check_c3w.py --mutate=c3      every C lowered by 0.1%: BHi <= C in 2 must fail, 4 times (exit 1)
    python3 check_c3w.py --mutate=sup     every C raised by 0.1%: C <= remainder_sup in 2 must fail, 4 times
    python3 check_c3w.py --mutate=omega   the R_m of omega_inf used at 1.01 omega_inf: 1 must fail, 6 times
    python3 check_c3w.py --mutate=j4      j^4 in place of j^3 in 3: 3 must fail, 16 times

Run from lean/scratch1135/c3w/ with the repository venv (python-flint, mpmath, sympy).
"""
import os
import re
import sys
from fractions import Fraction as Fr

import mpmath as mp

MUT = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--mutate=")), "")
assert MUT in ("", "c3", "sup", "omega", "j4"), MUT
HERE = os.path.dirname(os.path.abspath(__file__))
LEAN = os.path.abspath(os.path.join(HERE, "..", ".."))
REPO = os.path.abspath(os.path.join(LEAN, ".."))
sys.path.insert(0, os.path.join(REPO, "solver", "proof"))
sys.path.insert(0, HERE)
import consts                                               # noqa: E402
import exact_sigma as es                                    # noqa: E402
from flint import acb, arb, ctx                             # noqa: E402

mp.mp.dps = 30
src = open(os.path.join(LEAN, "DSS", "DarbouxSigmaBw.lean"), encoding="utf-8").read()


def lean_frac(name):
    m = re.search(r"abbrev %s : ℝ := (\d+) / (\d+)\n" % re.escape(name), src)
    return Fr(int(m.group(1)), int(m.group(2)))


def lean_const(thm):
    m = re.search(r"theorem %s :\n\s+BHi .*≤ (\d+) / (\d+) := by" % re.escape(thm), src)
    return Fr(int(m.group(1)), int(m.group(2)))


OM0 = Fr(9555341, 2500000)
R = {tag: [lean_frac("R%d_%s" % (m, tag)) for m in range(3)] for tag in ("99", "100", "101")}
if MUT == "omega":
    R["101"] = R["100"]
ROWS = [("99", Fr(99, 100), 1600, "BHi_99"), ("100", Fr(1), 1600, "BHi_100"), ("101", Fr(101, 100), 1600, "BHi_101"),
        ("100", Fr(1), 200, "BHi_100_200")]
OMI = 2 * mp.pi / mp.mpf("1.64389375")
I = mp.mpc(0, 1)
fails = []


def check(ok, what):
    print(("  ok    " if ok else "  FAIL  ") + what)
    if not ok:
        fails.append(what)


def rest_seq(w, N):
    """rest_j/T^+_{j+1} for j <= N, from the sequences (exact_sigma.sequences' recursion); check_row16b.py's"""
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
        return r / Tp[j + 1]
    return rest


def r_m(w, m):
    return abs((m + (1 + I * w) / 2) * (m + (2 + I * w) / 2) / (m + 1))


print("1. Omega and the R_m")
for tag, c in (("99", Fr(99, 100)), ("100", Fr(1)), ("101", Fr(101, 100))):
    Om = c * OM0
    w = mp.mpf(c.numerator) / c.denominator * OMI
    check(mp.mpf(Om.numerator) / Om.denominator >= w,
          "c %s: Omega = %.9f >= c omega_inf = %s" % (c, float(Om), mp.nstr(w, 10)))
    for m in range(3):
        Rm = R[tag][m]
        check(Rm * Rm >= consts.rsq(m, Om), "c %s, m %d: R^2 - r^2(Omega) = %.3e (exact, >= 0)"
              % (c, m, float(Rm * Rm - consts.rsq(m, Om))))
        check(mp.mpf(Rm.numerator) / Rm.denominator >= r_m(w, m), "c %s, m %d: R = %.7f >= r_m(c omega_inf) = %s"
              % (c, m, float(Rm), mp.nstr(r_m(w, m), 8)))

print("2. BHi <= C <= remainder_sup")
ctx.prec = 256
for tag, c, J, thm in ROWS:
    C = lean_const(thm) * {"c3": Fr(999, 1000), "sup": Fr(1001, 1000)}.get(MUT, 1)
    T1, T2, T3 = R[tag][0], R[tag][0] * R[tag][1], R[tag][0] * R[tag][1] * R[tag][2]
    bhi = consts.BHi(c * OM0, T1, T2, T3, Fr(1, J))
    check(bhi <= C, "c %s, J %d: BHi = %.6f <= C = %s (exact)" % (c, J, float(bhi), float(C)))
    wb = acb(arb(c.numerator) / c.denominator * 2 * arb.pi() / arb("1.64389375"))   # exact_sigma.main's w
    rs = es.remainder_sup(wb, J)
    check(arb(C.numerator) / C.denominator <= rs,
          "c %s, J %d: C = %s <= remainder_sup = %.6f" % (c, J, float(C), float(rs)))
C800 = Fr(1103, 10) * (Fr(1001, 1000) if MUT == "sup" else 1)   # DarbouxSigmaB.C3, j >= 800
rs = es.remainder_sup(acb(2 * arb.pi() / arb("1.64389375")), 800)
check(arb(C800.numerator) / C800.denominator <= rs,
      "c 1, J 800: C = %s (DarbouxSigmaB's C3) <= remainder_sup = %.6f" % (float(C800), float(rs)))

print("3. j^3 |r_j/T_{j+1}| <= C at c omega_inf")
rests = {}
for tag, c, J, thm in ROWS:
    C = lean_const(thm)
    w = mp.mpf(c.numerator) / c.denominator * OMI
    js = (J, J + 1, J + 37, J + 100)
    if tag not in rests:
        rests[tag] = rest_seq(w, 1700)
    rest = rests[tag]
    p = 4 if MUT == "j4" else 3
    for j in js:
        v = abs(rest(j)) * mp.mpf(j) ** p
        check(v <= mp.mpf(C.numerator) / C.denominator, "c %s, j %d: j^%d |r_j/T_{j+1}| = %s <= C = %s"
              % (c, j, p, mp.nstr(v, 6), float(C)))

print("mutation: %s" % (MUT or "none"))
print("%d failures" % len(fails))
sys.exit(1 if fails else 0)
