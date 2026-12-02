"""Independent check of lean/DSS/Proposition4Euler.lean (#1135, row 8: Proposition 4's step (i), Euler's integral and
its τ form). Runs no Lean. From this folder, with venv-314 (mpmath):

    python3 check_euler.py [--mutate=sign|two|P|wit]

  1. The binomial series: A(a, n) = (a)_n/n! against mpmath's binomial(a + n − 1, n) (`choose_eq`), and
     Σ_{n<400} A(a, n)uⁿ against (1 − u)^(−a) at complex a and ‖u‖ ≤ 1/2 (`binom_hasSum`).
  2. Euler's integral: Γ(c)/(Γ(b)Γ(c − b)) ∫₀¹ t^(b−1)(1 − t)^(c−b−1)(1 − zt)^(−a) dt by tanh-sinh quadrature at 40
     digits against mpmath's hyp2f1 (`euler`), at complex a, b, c, z with Re b, Re(c − b) ≥ 0.3 and ‖z‖ < 1.
  3. The τ form: ∫₀¹ of the same integrand against 2∫₀^∞ e^(−2(c−b)τ)(1 − e^(−2τ))^(b−1)(1 − z + ze^(−2τ))^(−a) dτ,
     both by quadrature (`euler_tau`).
  4. Step (i): x ₂F₁(α, β; κ; x²) from hyp2f1 against x P(κ) · 2∫₀^∞ e^(−τ/ε)G(τ) dτ by quadrature, with
     α = (1 + s)/2, β = (2 + s)/2, κ = (1 + 1/ε)/2, at s = ±iω_∞ and other s, x = 0.3, 0.5, 0.9 and ε with
     Re β < κ (`y_tau`); G against τ^(s/2)H with H = exp((1 + s)τ + (s/2) log q(τ) − ((1 + s)/2) log w(τ)),
     q(τ) = (1 − e^(−2τ))/τ, w(τ) = 1 − x² + x²e^(−2τ) (`G_eq_Hg`); e^(−2(κ−β)τ) = e^(−τ/ε)e^((1+s)τ) (`tauI_kap`);
     Proposition4Rate's Q against P(κ)(2ε)^β(1 + ε)^(−β)Γ(β) (`Q_eq_P`).
  5. Witnesses: each statement of review/MustFail1135ze.lean is false at the point its docstring names, and the true
     statement holds there (or its hypothesis fails there).
Mutations, each must fail: --mutate=sign ((1 − zt)^(+a) in Euler's integrand and w^(+α) in step (i): parts 2, 3 and 4),
--mutate=two (the τ form without the factor 2: parts 3 and 4), --mutate=P (P = Γ(κ)/(Γ(β)Γ(κ)): parts 4 and 5),
--mutate=wit (each mutated statement judged by its true statement's test: part 5, all 20 witnesses).
Shared with the Lean proof: the definitions of A, the Euler integrand, the τ integrand, P, G, H, q, w, κ(ε) and Q, as
transcribed from DSS/Proposition4Euler.lean, Proposition4.lean and Proposition4Rate.lean, and the principal branch of
every power. Not shared: ₂F₁ is mpmath's hyp2f1 (not the series integrated term by term), the integrals are tanh-sinh
quadratures (no Beta integral, no dominated convergence, no change of variables), Γ is mpmath's gamma and rgamma.
The integral over (0, 1) is split at ½, with u = 1 − t passed exactly on (½, 1), and t = v^m, u = v^m, τ = v^m with
m Re b ≥ 1 (m Re(c − b) ≥ 1) near the singular endpoints; 1 − e^(−2τ) is −expm1(−2τ). Without the substitution
tanh-sinh drops the nodes whose weights fall below 10⁻⁴⁰, where t^(−0.7) still carries mass: a first run at
b = c − b = 0.3 stalled at 4.4×10⁻¹⁴ at every degree.
"""
import sys

import mpmath as mp

mp.mp.dps = 40
MUT = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), "")
assert MUT in ("", "sign", "two", "P", "wit"), MUT
W_INF = mp.mpf("3.82213590")                   # README.md, ω_∞ = 2π/Δ_∞ (check_numbers.py omega_quotes)
TOL = mp.mpf("1e-20")
fails = []


def rep(part, name, ok, info=""):
    print("  [%s] %-36s %s  %s" % (part, name, "PASS" if ok else "FAIL", info))
    if not ok:
        fails.append((part, name))


def rel(u, v):
    return abs(u - v) / max(abs(v), mp.mpf(10) ** -30)


def A(a, n):
    return mp.rf(a, n) / mp.factorial(n)


def eul(a, b, c, z, t, omt=None):
    """omt = 1 − t, passed exactly near t = 1."""
    omt = 1 - t if omt is None else omt
    return mp.power(t, b - 1) * mp.power(omt, c - b - 1) * mp.power(1 - z * t, a if MUT == "sign" else -a)


def tauI(a, b, c, z, tau):
    e = mp.exp(-2 * tau)
    return mp.exp(-2 * (c - b) * tau) * mp.power(-mp.expm1(-2 * tau), b - 1) * mp.power(1 - z + z * e, -a)


def mexp(p):
    """m with m Re p ≥ 1: after t = v^m the factor t^(p−1) dt = m v^(mp−1) dv is bounded at v = 0."""
    return max(1, int(mp.ceil(1 / p.real))) if isinstance(p, mp.mpc) else max(1, int(mp.ceil(1 / p)))


def I01(a, b, c, z):
    """∫₀¹ as ∫₀^½ eul(t) dt + ∫₀^½ eul(1 − u) du, with t = v^m and u = v^m near the endpoints."""
    h = mp.mpf(1) / 2
    m, n = mexp(mp.mpc(b)), mexp(mp.mpc(c - b))
    left = mp.quad(lambda v: m * v ** (m - 1) * eul(a, b, c, z, v ** m), [0, h ** (mp.mpf(1) / m)])
    right = mp.quad(lambda v: n * v ** (n - 1) * eul(a, b, c, z, 1 - v ** n, v ** n), [0, h ** (mp.mpf(1) / n)])
    return left + right


def Itau(a, b, c, z):
    two = 1 if MUT == "two" else 2
    m = mexp(mp.mpc(b))
    head = mp.quad(lambda v: m * v ** (m - 1) * tauI(a, b, c, z, v ** m), [0, 1])
    return two * (head + mp.quad(lambda tau: tauI(a, b, c, z, tau), [1, mp.inf]))


def P(beta, kap):
    if MUT == "P":
        return mp.gamma(kap) * mp.rgamma(beta) * mp.rgamma(kap)
    return mp.gamma(kap) * mp.rgamma(beta) * mp.rgamma(kap - beta)


def kapf(eps):
    return (1 + 1 / eps) / 2


def wf(x, tau):
    return 1 - x ** 2 + x ** 2 * mp.exp(-2 * tau)


def G(x, s, tau):
    return mp.exp((1 + s) * tau) * mp.power(1 - mp.exp(-2 * tau), s / 2) * mp.power(wf(x, tau), -(1 + s) / 2)


def H(x, s, tau):
    q = (1 - mp.exp(-2 * tau)) / tau
    return mp.exp((1 + s) * tau + s / 2 * mp.log(q) - (1 + s) / 2 * mp.log(wf(x, tau)))


def Q(beta, eps):                             # Proposition4Rate.Q, transcribed
    k = kapf(eps)
    return mp.gamma(k) / (mp.gamma(beta) * mp.gamma(k - beta)) * mp.power(2 * eps, beta) * \
        mp.power(1 + eps, -beta) * mp.gamma(beta)


print("1. binomial series")
worst = 0
for a in (mp.mpc("0.7", "0.3"), mp.mpc("-1.5", "2"), mp.mpf("2.5"), mp.mpc(0, W_INF)):
    for n in (0, 1, 2, 5, 17):
        worst = max(worst, rel(A(a, n), mp.binomial(a + n - 1, n)))
rep(1, "choose_eq", worst < TOL, "max rel %s" % mp.nstr(worst, 3))
worst = 0
for a in (mp.mpc("0.7", "0.3"), mp.mpc("-1.5", "2"), mp.mpf("2.5"), mp.mpc(0, W_INF)):
    for u in (mp.mpf("0.5"), mp.mpc("0.3", "-0.35"), mp.mpc("-0.49", "0.05"), mp.mpc(0, "0.5")):
        sm, term = 0, mp.mpf(1)
        for n in range(400):
            sm += term
            term *= (a + n) / (n + 1) * u
        worst = max(worst, rel(sm, mp.power(1 - u, -a)))
rep(1, "binom_hasSum", worst < TOL, "max rel %s (16 points, 400 terms)" % mp.nstr(worst, 3))

print("2. Euler's integral")
PTS = [(mp.mpc("0.7", "0.3"), mp.mpc("0.8", "0.5"), mp.mpc("2.1", "0.4"), mp.mpc("0.5", "0.3")),
       (mp.mpc("-1.5", "2"), mp.mpf("0.3"), mp.mpf("0.6"), mp.mpf("-0.9")),
       (mp.mpf("0.5"), mp.mpc(1, W_INF / 2), mp.mpf("3"), mp.mpf("0.81")),
       (mp.mpc("2.5", "-1"), mp.mpc("1.2", "-0.7"), mp.mpc("3", "1"), mp.mpc("-0.2", "0.7"))]
worst = 0
for a, b, c, z in PTS:
    assert b.real > 0 and (c - b).real > 0 and abs(z) < 1
    lhs = mp.hyp2f1(a, b, c, z)
    rhs = mp.gamma(c) * mp.rgamma(b) * mp.rgamma(c - b) * I01(a, b, c, z)
    worst = max(worst, rel(rhs, lhs))
rep(2, "euler", worst < TOL, "max rel %s (4 points)" % mp.nstr(worst, 3))

print("3. the τ form")
worst = 0
for a, b, c, z in PTS + [(mp.mpf(0), mp.mpf(1), mp.mpf(2), mp.mpf(0))]:
    worst = max(worst, rel(Itau(a, b, c, z), I01(a, b, c, z)))
rep(3, "euler_tau", worst < TOL, "max rel %s (5 points)" % mp.nstr(worst, 3))

print("4. step (i)")
worst = worst_g = worst_e = 0
cnt = 0
for s in (mp.mpc(0, W_INF), mp.mpc(0, -W_INF), mp.mpf(0), mp.mpc("0.4", "1.3")):
    al, be = (1 + s) / 2, (2 + s) / 2
    for x in (mp.mpf("0.3"), mp.mpf("0.5"), mp.mpf("0.9")):
        for eps in (mp.mpf("0.5"), mp.mpf("0.1"), mp.mpf("0.02")):
            k = kapf(eps)
            assert 0 < be.real < k
            lhs = x * mp.hyp2f1(al, be, k, x ** 2)
            two = 1 if MUT == "two" else 2
            sgn = 1 if MUT == "sign" else -1
            integ = mp.quad(lambda t: mp.exp(-t / eps) * mp.exp((1 + s) * t) * mp.power(1 - mp.exp(-2 * t), s / 2)
                            * mp.power(wf(x, t), sgn * al), [0, eps, 10 * eps, mp.inf])
            rhs = x * P(be, k) * two * integ
            worst = max(worst, rel(rhs, lhs))
            cnt += 1
            for t in (mp.mpf("0.01"), mp.mpf("0.7"), mp.mpf(3)):
                worst_g = max(worst_g, rel(mp.power(t, s / 2) * H(x, s, t), G(x, s, t)))
                worst_e = max(worst_e, rel(mp.exp(-t / eps) * mp.exp((1 + s) * t), mp.exp(-2 * (k - be) * t)))
rep(4, "y_tau", worst < TOL, "max rel %s (%d points)" % (mp.nstr(worst, 3), cnt))
rep(4, "G_eq_Hg", worst_g < TOL, "max rel %s" % mp.nstr(worst_g, 3))
rep(4, "tauI_kap (exponent)", worst_e < TOL, "max rel %s" % mp.nstr(worst_e, 3))
worst = 0
for be in (mp.mpc(1, W_INF / 2), mp.mpc("0.6", "-0.4"), mp.mpc(1, 0)):
    for eps in (mp.mpf("1") / 3, mp.mpf("0.05")):
        k = kapf(eps)
        worst = max(worst, rel(P(be, k) * mp.power(2 * eps, be) * mp.power(1 + eps, -be) * mp.gamma(be), Q(be, eps)))
rep(4, "Q_eq_P", worst < TOL, "max rel %s" % mp.nstr(worst, 3))

print("5. witnesses of MustFail1135ze")


def W(name, true_ok, mut_false, info=""):
    """true_ok: the true statement holds at the point (or its hypothesis fails); mut_false: the mutated one fails."""
    if MUT == "wit":
        mut_false = not true_ok
    rep(5, name, bool(true_ok) and bool(mut_false), info)


e = mp.e
W("choose_eq", mp.binomial(1, 1) == A(1, 1), mp.binomial(2, 1) != A(1, 1), "a = n = 1: 1 = 1, 2 ≠ 1")
s2 = mp.nsum(lambda n: A(1, int(n)) * mp.mpf(1 / 2) ** n, [0, mp.inf])
W("binom_series", abs(s2 - mp.power(mp.mpf(1) / 2, -1)) < TOL, abs(s2 - mp.mpf(1) / 2) > 1, "Σ = %s" % mp.nstr(s2, 5))
W("binom_hasSum", abs(s2 - 2) < TOL, abs(s2 - mp.mpf(1) / 2) > 1, "a = 1, u = 1/2: 2 against 1/2")
W("summable_A", not (1 < 1), all(A(1, n) * 1 ** n == 1 for n in range(60)),
  "a = 1: A(1, n) = 1 for n < 60, so at r = 1 the terms do not tend to 0 (at r < 1 the true statement holds)")
W("not_pole", not (0 < 0), 0 <= 0 and mp.mpf(0) == -mp.mpf(0), "b = 0, k = 0: hypothesis 0 < 0 fails; 0 = −0")
W("re_add_nat_pos", not (0 < 0), 0 <= 0 and not (0 + 0 > 0), "b = n = 0")
W("Gamma_add_nat_eq", mp.gamma(2) == mp.gamma(2) * mp.rf(2, 0), mp.gamma(2) != mp.gamma(2) * mp.rf(2, 1),
  "b = 2, n = 0: 1 = 1, 1 ≠ 2")
W("poch_ne_zero", not (0 < 0), mp.rf(0, 1) == 0, "c = 0, n = 1: (0)_1 = 0")
bt = mp.quad(lambda t: (1 - t), [0, 1])
W("beta_term", abs(bt - mp.gamma(1) * mp.gamma(2) / mp.gamma(3)) < TOL,
  abs(bt - mp.gamma(1) * mp.gamma(2) * mp.gamma(3)) > 1, "b = 1, c = 3, n = 0: %s against 2" % mp.nstr(bt, 5))
rhs0 = mp.gamma(1) * mp.rgamma(1) * mp.rgamma(0)          # Lean: Γ(0) = 0 and x/0 = 0; mpmath: 1/Γ(0) = 0
W("euler", not (0 < 0), mp.hyp2f1(0, 1, 1, 0) == 1 and rhs0 == 0,
  "a = 0, b = c = 1, z = 0: Re(c − b) = 0; 1 against 0 (the factor 1/Γ(0) is 0)")
W("exp_real_cpow", mp.power(mp.exp(0), 1) == mp.exp(0), mp.power(mp.exp(0), 1) != mp.exp(0 + 1), "r = 0, w = 1")
W("image_f", all(mp.exp(-2 * t) > 0 for t in (mp.mpf(1), mp.mpf(100), mp.mpf(10) ** 6)),
  all(mp.exp(-2 * t) != 0 for t in (mp.mpf(1), mp.mpf(100), mp.mpf(10) ** 6)),
  "1 ∈ Ioc 0 1 but 1 − e^(−2τ) < 1 (e^(−2τ) > 0)")
d = mp.diff(lambda t: 1 - mp.exp(-2 * t), mp.mpf("0.7"))
W("hasDerivAt_f", abs(d - 2 * mp.exp(-mp.mpf("1.4"))) < TOL, abs(d + 2 * mp.exp(-mp.mpf("1.4"))) > mp.mpf("0.1"),
  "τ = 0.7: derivative %s" % mp.nstr(d, 6))
fu, fv = 1 - mp.exp(-2 * abs(mp.mpf(1) / 2 - 1)), 1 - mp.exp(-2 * abs(mp.mpf(3) / 2 - 1))
W("injOn_f", 1 - mp.exp(-1) != 1 - mp.exp(-3), fu == fv, "u = 1/2, v = 3/2: %s = %s" % (mp.nstr(fu, 6), mp.nstr(fv, 6)))
lhs = abs(2 * mp.exp(0)) * eul(0, 1, 1, 0, 1 - mp.exp(0))
W("subst_pt", lhs == 2 * tauI(0, 1, 1, 0, mp.mpf(0)), lhs != tauI(0, 1, 1, 0, mp.mpf(0)),
  "a = 0, b = c = 1, z = 0, τ = 0: 2 against 1")
i1, it = mp.quad(lambda t: 1, [0, 1]), mp.quad(lambda t: tauI(0, 1, 2, 0, t), [0, mp.inf])
W("euler_tau", abs(i1 - 2 * it) < TOL, abs(i1 - it) > mp.mpf("0.4"), "a = 0, b = 1, c = 2, z = 0: 1 against %s" %
  mp.nstr(it, 5))
be, ep = mp.mpf(1), mp.mpf(1) / 3
qt = P(be, kapf(ep)) * mp.power(2 * ep, be) * mp.power(1 + ep, -be) * mp.gamma(be)
qm = P(be, kapf(ep)) * mp.power(ep, be) * mp.power(1 + ep, -be) * mp.gamma(be)
W("Q_eq_P", abs(Q(be, ep) - qt) < TOL, abs(Q(be, ep) - qm) > mp.mpf("0.2"),
  "β = 1, ε = 1/3: %s against %s" % (mp.nstr(qt, 5), mp.nstr(qm, 5)))
lt = tauI(mp.mpf(1) / 2, 1, kapf(mp.mpf(1)), 0, mp.mpf(1))
W("tauI_kap", abs(lt - mp.exp(-1) * G(0, 0, 1)) < TOL, abs(lt - mp.exp(1) * G(0, 0, 1)) > 1,
  "x = 0, s = 0, ε = 1, τ = 1: %s against e^2 = %s" % (mp.nstr(lt, 5), mp.nstr(mp.exp(1) * G(0, 0, 1), 5)))
g2, h2 = G(mp.mpf(1) / 2, 0, mp.mpf(2)), H(mp.mpf(1) / 2, 0, mp.mpf(2))
W("G_eq_Hg", abs(g2 - h2) < TOL and g2 != 0, abs(g2 - 2 * h2) > 1, "x = 1/2, s = 0, τ = 2: G = %s" % mp.nstr(g2, 6))
xx, ep = mp.mpf(1) / 2, mp.mpf(1) / 2
yl = xx * mp.hyp2f1(mp.mpf(1) / 2, 1, kapf(ep), xx ** 2)
iy = mp.quad(lambda t: mp.exp(-t / ep) * G(xx, 0, t), [0, 1, mp.inf])
yr = xx * P(mp.mpf(1), kapf(ep)) * 2 * iy
W("y_tau", abs(yl - yr) < TOL and abs(yl - mp.atanh(xx)) < TOL, abs(yl - yr / 2) > mp.mpf("0.2"),
  "x = 1/2, s = 0, ε = 1/2: y = %s = artanh(1/2)" % mp.nstr(yl, 8))
print("FAIL" if fails else "PASS", "(%d failures; parts %s); mutate=%s" % (
    len(fails), sorted(set(p for p, _ in fails)), MUT or "none"))
sys.exit(1 if fails else 0)
