"""Independent check of lean/DSS/Proposition3Mean.lean (#1135, FORMAL.md row 7): <F^2> = (1/2pi) int_0^2pi F^2.

Runs no Lean and uses no product-to-sum identity: every integral is a quadrature of the integrand as written.
  part 1: int_0^2pi cos(m th) = 2pi [m = 0], int_0^2pi sin(m th) = 0, m = -6..6 (mpmath quad, 40 digits)
  part 2: int t_k = 0 and int t_j t'_k = pi (a a' + b b') [j = k] for j, k = 1..6, random coefficients
  part 3: <F^2> of 24 random F = c0 + sum_{k in S} (a_k cos k th + b_k sin k th), S in {0..8}, 0 in S for 8 of them,
          against (c0 + a_0)^2 + (1/2) sum_{k in S, k >= 1} (a_k^2 + b_k^2); for 0 not in S this is avgF2_trig. Also
          <(a sin th + b sin 3 th)^2> = (a^2 + b^2)/2 at 6 random (a, b), and the control premise
          <(sin th + sin th)^2> = 2 (two terms of one frequency).
  part 4: the profile F = 2.72 sin th + 0.22 sin 3 th: <F^2> = 3.7234; the light-cone factor
          exp(-int_0^x kern) = (1 - x^2)^3.7234 e^psi with |psi| <= C, C = int_0^2pi |F^2 - <F^2>| / |w|, at
          w = 1, -0.7, 2.5 and th0 = 0, 1.3: int_0^x kern dt by quadrature in t for x up to 0.99999, and in
          u = -log(1 - t^2) by Gauss-Legendre panels for U up to 10^4; the two agree where both exist.
  part 5: the 13 statements of review/MustFail1135zh.lean are false at the points their docstrings name.
--mutate: 'half' (no 1/2 in part 3's formula), 'zero' (0 in S counted like k >= 1), 'cross' (cross terms
a_j a_k + b_j b_k, j < k, kept), 'wit' (part 5 judges each mutated statement by its true statement's test).
Each must make the check exit 1. Shared with the Lean proof: the definition of <F^2> and kern (from the paper) and the
profile's coefficients. Not shared: the orthogonality proof (product to sum), Hosc and the periodicity argument."""
import argparse
import sys

import mpmath as mp
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("--mutate", default="", choices=["", "half", "zero", "cross", "wit"])
MUT = ap.parse_args().mutate
mp.mp.dps = 40
PI = mp.pi
rng = np.random.default_rng(1135)
fails = []


def report(part, ok, msg):
    print("part %d: %s  %s" % (part, "pass" if ok else "FAIL", msg))
    if not ok:
        fails.append(part)


def quad2pi(f, m=8):
    """int_0^2pi f by tanh-sinh on max(8, 4m) panels."""
    return mp.quad(f, mp.linspace(0, 2 * PI, max(8, 4 * m) + 1))


# part 1
worst = mp.mpf(0)
for m in range(-6, 7):
    ic = quad2pi(lambda t: mp.cos(m * t), abs(m))
    is_ = quad2pi(lambda t: mp.sin(m * t), abs(m))
    worst = max(worst, abs(ic - (2 * PI if m == 0 else 0)), abs(is_))
report(1, worst < mp.mpf("1e-30"), "m = -6..6: largest |quadrature - formula| %s (bound 1e-30)" % mp.nstr(worst, 3))


# part 2
def trm(a, b, k):
    return lambda t: a * mp.cos(k * t) + b * mp.sin(k * t)


worst = mp.mpf(0)
for j in range(1, 7):
    for k in range(1, 7):
        a, b, a2, b2 = [mp.mpf(float(v)) for v in rng.uniform(-2, 2, 4)]
        f, g = trm(a, b, j), trm(a2, b2, k)
        i1 = quad2pi(f, j)
        i2 = quad2pi(lambda t: f(t) * g(t), j + k)
        ref = PI * (a * a2 + b * b2) if j == k else 0
        worst = max(worst, abs(i1), abs(i2 - ref) / max(1, abs(ref)))
report(2, worst < mp.mpf("1e-30"), "j, k = 1..6: int t_k = 0 and int t_j t'_k = pi (a a' + b b') [j = k] to %s "
       "(bound 1e-30)" % mp.nstr(worst, 3))


# part 3
def avg(f, m):
    return quad2pi(lambda t: f(t) ** 2, m) / (2 * PI)


def formula(S, c0, a, b):
    if MUT == "zero":
        s = c0 ** 2 + sum(a[k] ** 2 + b[k] ** 2 for k in S) / 2
    else:
        s = (c0 + (a[0] if 0 in S else 0)) ** 2 + sum(a[k] ** 2 + b[k] ** 2 for k in S if k >= 1) / 2
    if MUT == "half":
        s = (c0 + (a[0] if 0 in S else 0)) ** 2 + sum(a[k] ** 2 + b[k] ** 2 for k in S if k >= 1)
    if MUT == "cross":
        ks = sorted(k for k in S if k >= 1)
        s += sum(a[j] * a[k] + b[j] * b[k] for i, j in enumerate(ks) for k in ks[i + 1:])
    return s


worst, n0 = mp.mpf(0), 0
for trial in range(24):
    size = int(rng.integers(1, 6))
    S = set(int(v) for v in rng.choice(np.arange(1, 9), size, replace=False))
    S = sorted(S | ({0} if trial % 3 == 0 else set()))
    n0 += 0 in S
    c0 = mp.mpf(float(rng.uniform(-1, 1)))
    a = {k: mp.mpf(float(rng.uniform(-2, 2))) for k in S}
    b = {k: mp.mpf(float(rng.uniform(-2, 2))) for k in S}
    f = lambda t, S=S, c0=c0, a=a, b=b: c0 + sum(a[k] * mp.cos(k * t) + b[k] * mp.sin(k * t) for k in S)
    q = avg(f, 2 * max(S))
    worst = max(worst, abs(q - formula(S, c0, a, b)) / max(1, abs(q)))
for _ in range(6):
    A, B = [mp.mpf(float(v)) for v in rng.uniform(-3, 3, 2)]
    q = avg(lambda t: A * mp.sin(t) + B * mp.sin(3 * t), 6)
    worst = max(worst, abs(q - formula([1, 3], 0, {1: 0, 3: 0}, {1: A, 3: B})) / max(1, abs(q)))
same = avg(lambda t: mp.sin(t) + mp.sin(t), 2)
ok = worst < mp.mpf("1e-30") and abs(same - 2) < mp.mpf("1e-30")
report(3, ok, "24 random F (%d with 0 in S) and 6 two-sine F: <F^2> matches the formula to %s (bound 1e-30); "
       "<(sin + sin)^2> = %s (control premise: 2, not 1)" % (n0, mp.nstr(worst, 3), mp.nstr(same, 12)))

# part 4
a1, a3 = mp.mpf("2.72"), mp.mpf("0.22")
F = lambda t: a1 * mp.sin(t) + a3 * mp.sin(3 * t)
avgP = avg(F, 6)
okp = abs(avgP - mp.mpf("3.7234")) < mp.mpf("1e-30")
th = np.linspace(0, 2 * np.pi, 2_000_001)
Fn = lambda t: 2.72 * np.sin(t) + 0.22 * np.sin(3 * t)
dev = np.abs(Fn(th) ** 2 - 3.7234)
L1 = float(np.sum((dev[1:] + dev[:-1]) / 2) * (th[1] - th[0]))
gl_x, gl_w = np.polynomial.legendre.leggauss(32)


def J_u(th0, w, Us):
    """int_0^U F(th0 - w u)^2 du for the U in Us, by 32-point Gauss-Legendre on panels of a quarter period."""
    h = 2 * np.pi / abs(w) / 4
    out, acc, u0 = {}, 0.0, 0.0
    for U in sorted(Us):
        while u0 < U:
            u1 = min(u0 + h, U)
            uu = (u1 - u0) / 2 * gl_x + (u1 + u0) / 2
            acc += (u1 - u0) / 2 * float(np.dot(gl_w, Fn(th0 - w * uu) ** 2))
            u0 = u1
        out[U] = acc
    return out


def I_t(th0, w, x):
    """int_0^x 2t F(th0 + w log(1 - t^2))^2 / (1 - t^2) dt by tanh-sinh in t."""
    U = -mp.log(1 - x ** 2)
    nb = int(mp.ceil(U * abs(w) * 8 / (2 * PI))) + 4
    pts = [mp.sqrt(1 - mp.exp(-U * i / nb)) for i in range(nb + 1)]
    pts[-1] = x
    return mp.quad(lambda t: 2 * t * F(th0 + w * mp.log(1 - t ** 2)) ** 2 / (1 - t ** 2), pts)


Us = [1, 10, 100, 500, 1000, 2000, 5000, 10000]
xs = [mp.mpf(v) for v in ("0.5", "0.9", "0.99", "0.999", "0.9999", "0.99999")]
agree, psi_true, psi_37, psi_0, okb = 0.0, 0.0, 0.0, 0.0, True
for w in (1.0, -0.7, 2.5):
    C = L1 / abs(w)
    for th0 in (0.0, 1.3):
        Ux = [float(-mp.log(1 - x ** 2)) for x in xs]
        J = J_u(th0, w, Us + Ux)
        for x, U in zip(xs, Ux):
            It = I_t(mp.mpf(th0), mp.mpf(w), x)
            agree = max(agree, abs(float(It) - J[U]) / max(1.0, abs(float(It))))
            p = float(-It + mp.mpf("3.7234") * U)
            psi_true = max(psi_true, abs(p) / C)
        for U in Us:
            psi_true = max(psi_true, abs(-J[U] + 3.7234 * U) / C)
            psi_37 = max(psi_37, abs(-J[U] + 3.7 * U) / C)
            psi_0 = max(psi_0, abs(-J[U]) / C)
ok = okp and agree < 1e-12 and psi_true <= 1
report(4, ok, "profile <F^2> = %s; t- and u-quadratures agree to %.2e (bound 1e-12); max |psi| / C = %.4f with "
       "exponent 3.7234 (bound 1), %.1f with 3.7, %.1f without gravity; int |F^2 - <F^2>| = %.6f"
       % (mp.nstr(avgP, 20), agree, psi_true, psi_37, psi_0, L1))

# part 5
tol = mp.mpf("1e-30")
P = PI / 2
fl = lambda t: (1 / t) if t != 0 else 0
fb = lambda t: (2.72 * mp.sin(t) + 0.22 * mp.sin(3 / t)) if t != 0 else 0
tm = 3 / (P + 2 * PI * 10 ** 6)
W = [
    ("integral_cos_int", abs(quad2pi(lambda t: 1) - PI) < tol, abs(quad2pi(lambda t: 1) - 2 * PI) < tol),
    ("integral_sin_int", abs(quad2pi(lambda t: mp.cos(0 * t))) < tol, abs(quad2pi(lambda t: mp.sin(0 * t))) < tol),
    ("continuous_trm", abs(fl(mp.mpf("1e-8")) - fl(0)) < 1, abs(mp.cos(mp.mpf("1e-8")) - mp.cos(0)) < 1),
    ("integral_trm", abs(quad2pi(trm(1, 0, 0))) < tol, abs(quad2pi(trm(1, 0, 1))) < tol),
    ("trm_mul", abs(trm(0, 1, 1)(P) ** 2 - ((0 - 1) / 2 * mp.cos(0) + (0 - 1) / 2 * mp.cos(2 * P))) < tol,
     abs(trm(0, 1, 1)(P) ** 2 - ((0 + 1) / mp.mpf(2) * mp.cos(0) + (0 - 1) / mp.mpf(2) * mp.cos(2 * P))) < tol),
    ("integral_trm_mul", abs(quad2pi(lambda t: mp.cos(t) ** 2) - 2 * PI) < tol,
     abs(quad2pi(lambda t: mp.cos(t) ** 2) - PI) < tol),
    ("avgF2_trig", abs(avg(mp.cos, 2) - 1) < tol, abs(avg(mp.cos, 2) - mp.mpf(1) / 2) < tol),
    ("avgF2_two_sines", abs(avg(lambda t: mp.sin(3 * t), 6) - mp.mpf(9) / 2) < tol,
     abs(avg(lambda t: mp.sin(3 * t), 6) - mp.mpf(1) / 2) < tol),
    ("avgF2_profile", abs(avgP - mp.mpf("3.7")) < tol, abs(avgP - mp.mpf("3.7234")) < tol),
    ("profile_continuous", abs(fb(tm) - fb(0)) < mp.mpf("0.1"), abs(F(tm) - F(0)) < mp.mpf("0.1")),
    ("profile_periodic", abs(F(P + PI) - F(P)) < tol, abs(F(P + 2 * PI) - F(P)) < tol),
    ("light_cone_profile", psi_37 <= 1, psi_true <= 1),
    ("consequence_i_profile", psi_0 <= 1, psi_true <= 1),
]
assert len(W) == 13 and len({n for n, _, _ in W}) == 13
held = [n for n, br, tr in W if (tr if MUT == "wit" else br)]
truefail = [n for n, br, tr in W if not tr]
report(5, not held and not truefail, "13 MustFail statements: false at their points: %d; true statements that fail "
       "there: %s" % (13 - len(held), truefail))
print("all parts pass" if not fails else "FAILED parts %s" % fails)
sys.exit(1 if fails else 0)
