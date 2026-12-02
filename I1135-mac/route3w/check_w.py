"""Independent check of lean/DSS/Route3W.lean (#1135 item 10, B6's weight W at j0 on route 3). Runs no Lean.

Part 1: nu |rho^{+1}_{j0}| for nu = 3..NU_MAX at j0 = max(2 nu, 10), from mpmath's complex products of
        a^lam_m = (m + alpha)(m + beta)/(m + 1), alpha = (1 + i lam w)/2, beta = (2 + i lam w)/2, at w = 2 pi/1.64389375.
Part 2: the steps of the proof, sampled: |rho^{+1}_l|^2 against the product of fac, fac decreasing in X for c >= 1,
        the crude bound for nu >= 5, and 3.6521 <= (w/2)^2 <= 3.6522.
Part 3: the rational inequalities of W_three, W_four, Kc_le and the three controls, in Python's exact fractions.
Part 4: the 21 MustFail1135zi statements are false at the points their docstrings name.

Shared with the Lean proof: the definitions of a, T, rho, omega and W, and the rational constants 3.6521, 3.6522 and
4.728e-4. Not shared: the product form's proof, the monotonicity and crude-bound proofs, and norm_num's arithmetic.

python3 check_w.py [--mutate=sq|W|crude|wit]; exits 1 when a part fails.
"""
import random
import sys
from fractions import Fraction as Fr

import mpmath as mp

mp.mp.dps = 40
MUT = None
for arg in sys.argv[1:]:
    if arg.startswith("--mutate="):
        MUT = arg.split("=", 1)[1]
        assert MUT in ("sq", "W", "crude", "wit"), MUT
W_OMEGA = 2 * mp.pi / mp.mpf("1.64389375")
WSUP = Fr(4729, 10 ** 7) if MUT != "W" else Fr(4728, 10 ** 7)
XLO, XHI = Fr(36521, 10000), Fr(36522, 10000)
NU_MAX = 2000
fails = []


def mpf(q):
    return mp.mpf(q.numerator) / q.denominator


def a(w, lam, m):
    al = (1 + 1j * lam * w) / 2
    be = (2 + 1j * lam * w) / 2
    return (m + al) * (m + be) / (m + 1)


def rho_abs(w, lam, nu, l):
    """|T^lam_l / T^nu_l| from the complex steps."""
    num, den = mp.mpc(1), mp.mpc(1)
    for m in range(l):
        num *= a(w, lam, m)
        den *= a(w, nu, m)
    return abs(num / den)


def fac(X, c, m):
    A, B = (m + Fr(1, 2)) ** 2 if isinstance(X, Fr) else (m + mp.mpf(1) / 2) ** 2, (m + 1) ** 2
    return (A + X) * (B + X) / ((A + c * X) * (B + c * X))


def G(X, c, l):
    g = Fr(1) if isinstance(X, Fr) else mp.mpf(1)
    for m in range(l):
        g *= fac(X, c, m)
    return g


def report(label, ok, detail):
    print("  %-58s %s  %s" % (label, "PASS" if ok else "FAIL", detail))
    if not ok:
        fails.append(label)


# Part 1
print("1. nu |rho^{+1}_{j0}| at w = 2 pi/1.64389375, j0 = max(2 nu, 10), nu = 3..%d" % NU_MAX)
best, arg, prev = mp.mpf(0), None, None
mono = True
for nu in range(3, NU_MAX + 1):
    v = nu * rho_abs(W_OMEGA, 1, nu, max(2 * nu, 10))
    if v > best:
        best, arg = v, nu
    if prev is not None and v > prev:
        mono = False
    prev = v
report("max over nu <= W = %s" % mp.nstr(mpf(WSUP), 4), best <= mpf(WSUP),
       "max %s at nu = %d, ratio to W %s" % (mp.nstr(best, 8), arg, mp.nstr(best / mpf(WSUP), 6)))
print("  decreasing in nu over 3..%d: %s (not used by the proof)" % (NU_MAX, mono))
v2 = 2 * rho_abs(W_OMEGA, 1, 2, 10)
print("  nu = 2 (outside the theorem): 2|rho_10| = %s = %s W" % (mp.nstr(v2, 8), mp.nstr(v2 / mpf(WSUP), 5)))

# Part 2
print("2. the proof's steps, sampled")
rng = random.Random(1135)
worst = mp.mpf(0)
for _ in range(40):
    w = mp.mpf(rng.uniform(0.1, 6))
    nu = rng.choice([rng.uniform(0.2, 9), rng.randint(1, 12)])
    l = rng.randint(0, 25)
    lhs = rho_abs(w, 1, nu, l) ** 2
    rhs = G((w / 2) ** 2, mp.mpf(nu) ** 2 if MUT != "sq" else mp.mpf(nu), l)
    worst = max(worst, abs(lhs - rhs) / rhs)
report("|rho^{+1}_l|^2 = prod_{m<l} fac((w/2)^2, nu^2, m), 40 random", worst < mp.mpf("1e-30"),
       "max relative difference %s (bound 1e-30)" % mp.nstr(worst, 3))
bad = 0
for _ in range(2000):
    X, Y = sorted(Fr(rng.randint(1, 10 ** 6), rng.randint(1, 10 ** 4)) for _ in range(2))
    c = 1 + Fr(rng.randint(0, 10 ** 6), rng.randint(1, 10 ** 4))
    m = rng.randint(0, 30)
    if not fac(Y, c, m) <= fac(X, c, m):
        bad += 1
report("fac(Y, c, m) <= fac(X, c, m) for 0 < X <= Y, c >= 1, 2000 random", bad == 0, "%d violations" % bad)
bad = 0
for _ in range(2000):
    X0 = Fr(rng.randint(1, 10 ** 6), rng.randint(1, 10 ** 4))
    X = X0 + Fr(rng.randint(0, 10 ** 6), rng.randint(1, 10 ** 4))
    c = Fr(rng.randint(1, 10 ** 6), rng.randint(1, 10 ** 4))
    m = rng.randint(0, 30)
    A, B = (m + Fr(1, 2)) ** 2, Fr(m + 1) ** 2
    bound = (1 + A / X0) * (1 + B / X0) / c ** (2 if MUT != "crude" else 3)
    if not fac(X, c, m) <= bound:
        bad += 1
report("fac(X, c, m) <= (1 + A/X0)(1 + B/X0)/c^2, 2000 random", bad == 0, "%d violations" % bad)
X = (W_OMEGA / 2) ** 2
report("3.6521 <= (w/2)^2 <= 3.6522", mpf(XLO) <= X <= mpf(XHI), "(w/2)^2 = %s" % mp.nstr(X, 12))

# Part 3
print("3. the rational inequalities, exact fractions")
W2 = WSUP ** 2
r3 = 9 * G(XLO, 9, 10) / W2
r4 = 16 * G(XLO, 16, 10) / W2
Kc = Fr(1)
for m in range(10):
    Kc *= (1 + (m + Fr(1, 2)) ** 2 / XLO) * (1 + Fr(m + 1) ** 2 / XLO)
r5 = Kc / Fr(5) ** 38 / W2
report("W_three: 9 G(3.6521, 9, 10) <= W^2", r3 <= 1, "ratio %s" % mp.nstr(mpf(r3), 8))
report("W_four: 16 G(3.6521, 16, 10) <= W^2", r4 <= 1, "ratio %s" % mp.nstr(mpf(r4), 8))
report("Kc_le: Kc/5^38 <= W^2", r5 <= 1, "ratio %s" % mp.nstr(mpf(r5), 8))
crude_ok = all(nu * nu * G(XLO, nu * nu, 10) <= Kc / Fr(nu) ** 38 for nu in range(5, 41))
report("nu^2 G(3.6521, nu^2, 10) <= Kc/nu^38, nu = 5..40", crude_ok, "")
c1 = 9 * G(XHI, 9, 10) / Fr(4728, 10 ** 7) ** 2
c2 = 9 * G(XHI, 9, 9) / W2
c3 = 4 * G(XHI, 4, 10) / W2
report("control_W_tight: 9 G(3.6522, 9, 10) > (4.728e-4)^2", c1 > 1, "ratio %s" % mp.nstr(mpf(c1), 8))
report("control_j9: 9 G(3.6522, 9, 9) > W^2", c2 > 1, "ratio %s" % mp.nstr(mpf(c2), 6))
report("control_nu2: 4 G(3.6522, 4, 10) > W^2", c3 > 1, "ratio %s" % mp.nstr(mpf(c3), 6))

# Part 4: each entry is (mutated statement holds at the point, true statement holds at the point). For the three
# tail breaks, hC at nu = 3, j = 10, p = -1 is split_check.py's part 5 (raw I1135-mac/split); here the right side
# K p nu/j^2 is negative there, below the norm.
print("4. the MustFail1135zi statements at their points")
W = mpf(Fr(4729, 10 ** 7))
rho10 = {nu: rho_abs(W_OMEGA, 1, nu, 10) for nu in (2, 3, 4)}
r31 = 3 * rho_abs(W_OMEGA, 1, 3, 1)
Kc_true = mpf(Kc)
wit = {
    "fac_nonneg": (fac(Fr(1), Fr(1), 0) <= 0, 0 <= fac(Fr(1), Fr(1), 0)),
    "G_nonneg": (G(Fr(1), Fr(1), 0) <= 0, 0 <= G(Fr(1), Fr(1), 0)),
    "norm_rho_sq": (abs(rho_abs(mp.mpf(2), 1, 2, 1) ** 2 - mpf(G(Fr(1), Fr(2), 1))) < mp.mpf("1e-30"),
                    abs(rho_abs(mp.mpf(2), 1, 2, 1) ** 2 - mpf(G(Fr(1), Fr(4), 1))) < mp.mpf("1e-30")),
    "ratio_anti": ((1 + Fr(2)) / (1 + 0 * Fr(2)) <= (1 + Fr(1)) / (1 + 0 * Fr(1)), True),
    "fac_anti": (fac(Fr(1), Fr(4), 0) <= fac(Fr(2), Fr(4), 0), fac(Fr(2), Fr(4), 0) <= fac(Fr(1), Fr(4), 0)),
    "G_anti": (G(Fr(1), Fr(4), 1) <= G(Fr(2), Fr(4), 1), G(Fr(2), Fr(4), 1) <= G(Fr(1), Fr(4), 1)),
    "half_ω": (abs(W_OMEGA / 2 - mp.pi / mp.mpf("1.6438937")) < mp.mpf("1e-30"),
               abs(W_OMEGA / 2 - mp.pi / mp.mpf("1.64389375")) < mp.mpf("1e-30")),
    "X_ge": (mp.mpf("3.6522") <= X, mp.mpf("3.6521") <= X),
    "X_le": (X <= mp.mpf("3.6521"), X <= mp.mpf("3.6522")),
    "W_three": (9 * rho10[3] ** 2 <= W ** 2 * mp.mpf("0.99"), 9 * rho10[3] ** 2 <= W ** 2),
    "W_four": (16 * rho10[4] ** 2 <= W ** 2 / 1000, 16 * rho10[4] ** 2 <= W ** 2),
    "fac_le_crude": (fac(Fr(1), Fr(2), 0) <= (1 + Fr(1, 4)) * (1 + Fr(1)) / Fr(2) ** 3,
                     fac(Fr(1), Fr(2), 0) <= (1 + Fr(1, 4)) * (1 + Fr(1)) / Fr(2) ** 2),
    "Kc_nonneg": (Kc_true <= 0, 0 <= Kc_true),
    "Kc_le": (Kc_true / mp.mpf(4) ** 38 <= W ** 2, Kc_true / mp.mpf(5) ** 38 <= W ** 2),
    "W_five": (4 * rho10[2] ** 2 <= W ** 2, 25 * rho_abs(W_OMEGA, 1, 5, 10) ** 2 <= W ** 2),
    "W_le": (2 * rho10[2] <= W, 3 * rho10[3] <= W),
    "weight_pm_W": (rho10[2] * 4 <= W * 2, rho_abs(W_OMEGA, 1, 3, 10) * 9 <= W * 3),
    "tail_split_minus_W": (mp.mpf(284492) / 10000 * -1 * 3 / 100 >= 0, mp.mpf(284492) / 10000 * 1 * 3 / 100 >= 0),
    "tail_split_zero_W": (mp.mpf(568735) / 10000 * -1 * 3 / 100 >= 0, mp.mpf(568735) / 10000 * 1 * 3 / 100 >= 0),
    "tail_split_plus_W": (mp.mpf(4766110) * -1 * 3 / 100 >= 0, mp.mpf(4766110) * 1 * 3 / 100 >= 0),
    "not_le_of_G": (not (0 <= X and 1 < 9 * G(Fr(0), Fr(9), 1)) or not (r31 <= 1), True),
}
assert len(wit) == 21
nfalse = 0
for name, (mut, true) in wit.items():
    held = true if MUT == "wit" else mut
    if not held:
        nfalse += 1
    else:
        print("  holds at its point: wrong_%s" % name)
report("mutated statements false at their points", nfalse == len(wit), "%d of %d" % (nfalse, len(wit)))
print("  values: |rho^{+1}_1|^2 at w = 2, nu = 2: %s (2/17 = %s); 3|rho^{+1}_1| at nu = 3: %s; 4|rho_10|^2/W^2 at "
      "nu = 2: %s; Kc/4^38/W^2 = %s" % (mp.nstr(rho_abs(mp.mpf(2), 1, 2, 1) ** 2, 10), mp.nstr(mp.mpf(2) / 17, 10),
                                         mp.nstr(r31, 6), mp.nstr(4 * rho10[2] ** 2 / W ** 2, 6),
                                         mp.nstr(Kc_true / mp.mpf(4) ** 38 / W ** 2, 4)))
print("  9|rho_10|^2/W^2 at nu = 3: %s; 16|rho_10|^2/W^2 at nu = 4: %s; |rho_10| 4 at nu = 2: %s"
      % (mp.nstr(9 * rho10[3] ** 2 / W ** 2, 6), mp.nstr(16 * rho10[4] ** 2 / W ** 2, 6), mp.nstr(4 * rho10[2], 6)))
print("all parts pass" if not fails else "FAILED: %s" % fails)
sys.exit(1 if fails else 0)
