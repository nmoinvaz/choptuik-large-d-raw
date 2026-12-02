"""Independent check of lean/DSS/Proposition4Watson.lean (#1135, row 8: Proposition 4's step (ii), Watson's lemma).
Runs no Lean. From this folder, with venv-314 (mpmath):

    python3 check_watson.py [--mutate=gamma|pow|two|wit]

  1. The Laplace transform of a power: ∫₀^∞ e^(−τ/ε)τ^(a−1) dτ by tanh-sinh quadrature at 40 digits against
     ε^aΓ(a), at complex and real a with Re a ≥ 0.3 and ε = 0.1, 1, 3 (`laplace_cpow`, `laplace_rpow`).
  2. H's Taylor coefficients: H = exp((1 + s)t + (s/2) Log q(t) − ((1 + s)/2) Log w(t)) with q(t) = (1 − e^(−2t))/t,
     w(t) = 1 − x² + x²e^(−2t), at x = 0.6; H_m by the trapezoidal Cauchy integral on |t| = 0.4 and on |t| = 0.6
     (they agree only if H is analytic in the disc, `analyticAt_Hg`); H_0 = 2^(s/2); Σ_{m<60} H_m t^m against H(t).
  3. Step (ii) (`watson`, `step_ii`): I(ε) = 2∫₀^∞ e^(−τ/ε)G dτ by quadrature, with G = e^((1+s)τ)(1 − e^(−2τ))^(s/2)
     w^(−(1+s)/2), and c_N(ε) = (I − 2Σ_{m<N} H_mΓ(m + β)ε^(m+β))/ε^(N+β) for N = 0..5 at ε = 0.02, 0.01, 0.005;
     r_N = |c_N| is the remainder over ε^(N + Re β). Pass: d_N = |c_N/L_N − 1| with L_N = 2H_NΓ(N + β) is below 0.1
     at ε = 0.005 and within 5% of the next term's share |L_{N+1}/L_N|ε there (the remainder is O(ε^(N + Re β)), not
     smaller, and its next term is the series'). At s = 1.3i, −0.5 + 0.7i and iω_∞, x = 0.6 (β = (2 + s)/2).
     A first criterion, r_N/|L_N| closer to 1 at ε = 0.005 than at 0.02, failed at s = 1.3i, N = 4: the next term
     turns with the phase ε^(i Im β) against L_N, so |c_N| − |L_N| is not monotone while d_N halves with ε.
  4. Steps (i) and (ii) (`y_watson`): the same r_N with I = ₂F₁(α, β; κ; x²)/P(κ) from mpmath's hyp2f1 (the R of
     y_watson is I − 2Σ), and the two I against each other.
  5. Witnesses: each statement of review/MustFail1135zf.lean is false at the point its docstring names, and the true
     statement holds there (or its hypothesis fails there). Divergent integrals are shown by ∫ over growing ranges.
Mutations, each must fail: --mutate=gamma (Γ(m + β + 1) in place of Γ(m + β): parts 1, 3 and 4), --mutate=pow
(ε^(m+β−1) in place of ε^(m+β): parts 1, 3 and 4), --mutate=two (the sum without its factor 2: parts 3 and 4),
--mutate=wit (each mutated statement judged by its true statement's test: part 5, all 22 witnesses).
Shared with the Lean proof: the definitions of G, H, q, w, κ(ε), P and the τ integrand, as transcribed from
DSS/Proposition4.lean and DSS/Proposition4Euler.lean, and the principal branch of every power and logarithm. Not
shared: the coefficients H_m are Cauchy integrals (no power series from Mathlib's analyticity), the integrals are
tanh-sinh quadratures (no split at δ, no dominated convergence), ₂F₁ is mpmath's hyp2f1, Γ is mpmath's gamma.
The integral I is taken in u = τ/ε, with u = v^m and m Re β ≥ 1 on (0, 1).
"""
import sys

import mpmath as mp

mp.mp.dps = 40
MUT = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), "")
assert MUT in ("", "gamma", "pow", "two", "wit"), MUT
W_INF = mp.mpf("3.82213590")                   # README.md, ω_∞ = 2π/Δ_∞ (check_numbers.py omega_quotes)
TOL = mp.mpf("1e-20")
fails = []


def rep(part, name, ok, info=""):
    print("  [%s] %-36s %s  %s" % (part, name, "PASS" if ok else "FAIL", info))
    if not ok:
        fails.append((part, name))


def rel(u, v):
    return abs(u - v) / max(abs(v), mp.mpf(10) ** -30)


def lap(a, eps):
    """The claimed Laplace transform of τ^(a−1): ε^aΓ(a)."""
    if MUT == "gamma":
        return mp.power(eps, a) * mp.gamma(a + 1)
    if MUT == "pow":
        return mp.power(eps, a - 1) * mp.gamma(a)
    return mp.power(eps, a) * mp.gamma(a)


def mexp(p):
    """m with m Re p ≥ 1: after u = v^m the factor u^(p−1) du = m v^(mp−1) dv is bounded at v = 0."""
    return max(1, int(mp.ceil(1 / mp.re(p))))


def wf(x, t):
    return 1 - x ** 2 + x ** 2 * mp.exp(-2 * t)


def G(x, s, tau):
    return mp.exp((1 + s) * tau) * mp.power(-mp.expm1(-2 * tau), s / 2) * mp.power(wf(x, tau), -(1 + s) / 2)


def H(x, s, t):
    q = 2 if t == 0 else -mp.expm1(-2 * t) / t
    return mp.exp((1 + s) * t + s / 2 * mp.log(q) - (1 + s) / 2 * mp.log(wf(x, t)))


def P(beta, kap):
    return mp.gamma(kap) * mp.rgamma(beta) * mp.rgamma(kap - beta)


def kapf(eps):
    return (1 + 1 / eps) / 2


def taylor(f, r, M, n=256):
    """H_0..H_{M−1} by the trapezoidal rule on |t| = r: H_m = (1/n) Σ_k f(t_k) t_k^(−m)."""
    pts = [r * mp.expjpi(2 * mp.mpf(k) / n) for k in range(n)]
    vals = [f(t) for t in pts]
    return [mp.fsum(v * mp.power(t, -m) for v, t in zip(vals, pts)) / n for m in range(M)]


def Iquad(x, s, eps):
    """2∫₀^∞ e^(−τ/ε)G dτ = 2ε∫₀^∞ e^(−u)G(εu) du."""
    beta = (2 + s) / 2
    m = mexp(beta)
    f = lambda u: mp.exp(-u) * G(x, s, eps * u)
    head = mp.quad(lambda v: m * v ** (m - 1) * f(v ** m), [0, 1])
    return 2 * eps * (head + mp.quad(f, [1, 5, 20, 60, mp.inf]))


def Ihyp(x, s, eps):
    """2∫ from step (i): x₂F₁(α, β; κ; x²) = x P(κ)·2∫."""
    a, b, k = (1 + s) / 2, (2 + s) / 2, kapf(eps)
    return mp.hyp2f1(a, b, k, x ** 2) / P(b, k)


def series(Hm, beta, eps, N):
    two = 1 if MUT == "two" else 2
    return two * mp.fsum(Hm[m] * lap(m + beta, eps) for m in range(N))


print("1. the Laplace transform of a power")
for a in (mp.mpf("0.3"), mp.mpf(1), mp.mpf("2.7"), mp.mpc("0.3", "1.9"), mp.mpc("1.5", "-0.8")):
    for eps in (mp.mpf("0.1"), mp.mpf(1), mp.mpf(3)):
        m = mexp(a)
        f = lambda u: mp.exp(-u / eps) * mp.power(u, a - 1)
        val = mp.quad(lambda v: m * v ** (m - 1) * f(v ** m), [0, 1]) + mp.quad(f, [1, 10, 100, mp.inf])
        name = "laplace_rpow" if isinstance(a, mp.mpf) else "laplace_cpow"
        rep(1, name, rel(val, lap(a, eps)) < TOL, "a = %s, ε = %s: rel %s" % (
            mp.nstr(a, 3), mp.nstr(eps, 2), mp.nstr(rel(val, lap(a, eps)), 3)))

print("2. H's Taylor coefficients")
X = mp.mpf("0.6")
SS = [mp.mpc(0, "1.3"), mp.mpc("-0.5", "0.7"), mp.mpc(0, W_INF)]
HM = {}
for s in SS:
    h4 = taylor(lambda t: H(X, s, t), mp.mpf("0.4"), 60)
    h6 = taylor(lambda t: H(X, s, t), mp.mpf("0.6"), 60)
    d = max(abs(u - v) * mp.mpf("0.6") ** m for m, (u, v) in enumerate(zip(h4, h6)))
    rep(2, "analyticAt_Hg (two radii)", d < TOL, "s = %s: max |ΔH_m| 0.6^m = %s" % (mp.nstr(s, 4), mp.nstr(d, 3)))
    rep(2, "H_0 = 2^(s/2)", rel(h4[0], mp.power(2, s / 2)) < TOL, "H_0 = %s" % mp.nstr(h4[0], 8))
    for t in (mp.mpf("0.2"), mp.mpc(0, "0.3"), mp.mpc("-0.15", "0.1")):
        sm = mp.fsum(h4[m] * t ** m for m in range(60))
        rep(2, "Σ H_m t^m = H(t)", rel(sm, H(X, s, t)) < mp.mpf("1e-18"), "t = %s: rel %s" % (
            mp.nstr(t, 3), mp.nstr(rel(sm, H(X, s, t)), 3)))
    HM[s] = h4
    print("      |H_m|, m = 0..6:", ", ".join(mp.nstr(abs(h), 4) for h in h4[:7]))

EPS = [mp.mpf("0.02"), mp.mpf("0.01"), mp.mpf("0.005")]
for part, label, Ifun in ((3, "step_ii (quadrature)", Iquad), (4, "y_watson (hyp2f1)", Ihyp)):
    print("%d. %s" % (part, label))
    for s in SS:
        beta = (2 + s) / 2
        Iv = {eps: Ifun(X, s, eps) for eps in EPS}
        if part == 4:
            for eps in EPS:
                d = rel(Iv[eps], Iquad(X, s, eps))
                rep(4, "y_tau: hyp2f1 = quadrature", d < TOL, "s = %s, ε = %s: rel %s" % (
                    mp.nstr(s, 4), mp.nstr(eps, 2), mp.nstr(d, 3)))
        for N in range(6):
            L, L1 = (2 * HM[s][n] * mp.gamma(n + beta) for n in (N, N + 1))
            c = [(Iv[eps] - series(HM[s], beta, eps, N)) / mp.power(eps, N + beta) for eps in EPS]
            d = abs(c[-1] / L - 1)
            pred = abs(L1 / L) * EPS[-1]
            rep(part, "c_%d → 2H_%dΓ(%d + β)" % (N, N, N), d < mp.mpf("0.1") and abs(d / pred - 1) < mp.mpf("0.05"),
                "s = %s: r = %s; |L| %s; d %s, next term %s" % (mp.nstr(s, 4), ", ".join(mp.nstr(abs(v), 6) for v in c),
                                                           mp.nstr(abs(L), 6), mp.nstr(d, 4), mp.nstr(pred, 4)))

print("5. witnesses of MustFail1135zf")


def W(name, true_ok, mut_false, info=""):
    """true_ok: the true statement holds at the point (or its hypothesis fails); mut_false: the mutated one fails."""
    if MUT == "wit":
        mut_false = not true_ok
    rep(5, name, bool(true_ok) and bool(mut_false), info)


def grows(f, lo_pts):
    """∫ of f over the ranges lo_pts[i]; the partial integrals grow by more than 5 between consecutive ranges."""
    vals = [mp.quad(f, p) for p in lo_pts]
    return all(b - a > 5 for a, b in zip(vals, vals[1:])), vals


one, two_, half = mp.mpf(1), mp.mpf(2), mp.mpf(1) / 2
lq = mp.quad(lambda t: mp.exp(-t / 2), [0, mp.inf])
W("laplace_cpow", abs(lq - mp.power(2, 1) * mp.gamma(1)) < TOL, abs(lq - mp.power(2, 0) * mp.gamma(1)) > half,
  "a = 1, ε = 2: %s against 1" % mp.nstr(lq, 5))
W("cpow_ofReal_ne_zero", mp.power(two_, 0) != 0, mp.power(two_, 0) == 1, "a = 0, ε = 2: 2^0 = 1")
LOG_RANGES = [[mp.mpf(10) ** -j for j in range(k, -1, -1)] for k in (5, 10, 15)]
lg, lv = grows(lambda t: mp.exp(-t) / t, LOG_RANGES)
W("integrableOn_laplace_cpow", not (0 < 0), lg, "a = 0, ε = 1: ∫ e^(−τ)/τ over (10^−k, 1), k = 5, 10, 15: %s" %
  ", ".join(mp.nstr(v, 4) for v in lv))
W("laplace_rpow", abs(lq - 2 * mp.gamma(1)) < TOL, abs(lq - mp.gamma(1)) > half, "a = 1, ε = 2: 2 against 1")
W("integrableOn_laplace_rpow", not (0 < 0), lg, "a = 0, ε = 1: as above")
W("exp_neg_div_le", not (0 < 0), mp.exp(-0 / half) > half, "δ = 0, p = 1, ε = 1/2: e^0 = 1 > 1/2")
ne = abs(mp.exp(mp.mpc(-1, 0)))
W("norm_exp_div", abs(ne - mp.exp(-1)) < TOL, abs(ne - mp.e) > 1, "τ = ε = 1: %s against e" % mp.nstr(ne, 6))
c1 = [one] + [0] * 5                                       # the series of the constant 1
ps = lambda N, y: mp.fsum(c1[m] * y ** m for m in range(N))
W("partialSum_eq", ps(0, half) == 0, ps(1, half) != ps(0, half), "N = 0: partialSum 1 = 1 against psum 0 = 0")
okc = all(abs(1 - ps(0, y)) <= 1 * abs(y) ** 0 for y in (mp.mpf("1e-9"), half))
W("local_bound", okc, all(not (1 <= c * (1 / (2 * c))) for c in (one, mp.mpf(10), mp.mpf(10) ** 6)),
  "H = 1, N = 0: 1 ≤ 1·‖y‖^0 holds; 1 ≤ c‖y‖ fails at ‖y‖ = 1/(2c)")
W("rem_bound", all(abs(1 - 0) <= 1 * t ** 0 for t in (mp.mpf("1e-9"), half)),
  all(not (1 <= K * (1 / (2 * K))) for K in (one, mp.mpf(10), mp.mpf(10) ** 6)),
  "β = 1, H = G = 1, N = 0: 1 ≤ Kτ^0 with K = 1; 1 ≤ Kτ fails at τ = 1/(2K)")
W("exp_split", not (2 <= 1), mp.exp(-one / 2) > mp.exp(0) * mp.exp(-one),
  "ε = 2, ε₀ = 1, δ = 0, τ = 1: e^(−1/2) = %s > e^(−1) = %s" % (mp.nstr(mp.exp(-half), 5), mp.nstr(mp.exp(-1), 5)))
g1 = mp.quad(lambda t: mp.exp(-t) * mp.exp(t / 2), [0, mp.inf])
sg, sv = grows(lambda t: mp.exp(-t / 4) * mp.exp(t / 2), [[0, 20], [0, 30], [0, 40]])
W("integrableOn_shift", not (4 <= 1) and abs(g1 - 2) < TOL, sg,
  "G = e^(τ/2), ε₀ = 1 (∫ = %s), ε = 4: ∫ over (0, T), T = 20, 30, 40: %s" % (
      mp.nstr(g1, 5), ", ".join(mp.nstr(v, 5) for v in sv)))
lp = mp.quad(lambda t: mp.exp(-t) * t, [0, mp.inf])
W("laplace_poly", abs(lp - mp.gamma(2)) < TOL, abs(lp - mp.gamma(3)) > half, "β = 2, N = 1, H_0 = 1, ε = 1: %s "
  "against Γ(3) = 2" % mp.nstr(lp, 5))
wv = [(e, mp.quad(lambda t: mp.exp(-t / e), [0, e, mp.inf])) for e in (mp.mpf("1e-2"), mp.mpf("1e-4"))]
W("watson", all(abs(v / e - 1) < TOL for e, v in wv), wv[-1][1] / wv[-1][0] ** 2 > 1000,
  "β = 1, H = G = 1, N = 0: ∫ e^(−τ/ε) dτ / ε² = %s at ε = 10^−4" % mp.nstr(wv[-1][1] / wv[-1][0] ** 2, 5))
ONE_RANGES = [[0, 1 - mp.mpf(10) ** -5], [0, 1 - mp.mpf(10) ** -10], [0, 1 - mp.mpf(10) ** -15]]
eg, ev = grows(lambda t: 1 / (1 - t), ONE_RANGES)
W("integrableOn_eul", not (1 < 1), eg, "a = b = 1, c = 2, z = 1: ∫ 1/(1 − t) over (0, 1 − 10^−k), k = 5, 10, 15: %s"
  % ", ".join(mp.nstr(v, 4) for v in ev))


def tauI(a, b, c, z, tau):
    return mp.exp(-2 * (c - b) * tau) * mp.power(-mp.expm1(-2 * tau), b - 1) * mp.power(1 - z + z * mp.exp(-2 * tau),
                                                                                         -a)


tv = [tauI(0, 1, 1, 0, mp.mpf(t)) for t in ("0.5", "10", "100")]
W("integrableOn_tauI", not (0 < 0), all(v == 1 for v in tv), "a = 0, b = c = 1, z = 0: the integrand is %s at τ = "
  "0.5, 10, 100" % ", ".join(mp.nstr(v, 3) for v in tv))
gv = [mp.exp(-t) * G(half, 0, t) for t in (mp.mpf(40), mp.mpf(80))]
tk = [tauI(mp.mpf(1) / 2, 1, kapf(one), mp.mpf(1) / 4, t) for t in (mp.mpf(40), mp.mpf(80))]
W("integrableOn_G", not (1 < kapf(one)), all(abs(v - mp.power(mp.mpf(3) / 4, -half)) < mp.mpf("1e-30") for v in gv)
  and all(abs(u - v) < TOL for u, v in zip(gv, tk)),
  "x = 1/2, s = 0, ε = 1 (κ = %s): e^(−τ)G = %s at τ = 40, 80" % (mp.nstr(kapf(one), 3), mp.nstr(gv[-1], 8)))
W("re_beta", mp.re((2 + mp.mpc(2)) / 2) == 1 + mp.mpf(2) / 2, mp.re((2 + mp.mpc(2)) / 2) != 1 + 2,
  "s = 2: 2 against 3")
e0 = mp.mpf(1) / (2 + 0)
W("exists_eps0", all(1 < kapf(e) for e in (e0, e0 / 3, mp.mpf("1e-6"))),
  all(not (1 < kapf(max(z, one))) for z in (mp.mpf("1e-3"), half, one, mp.mpf(7))),
  "s = 0: κ(ε) > 1 on (0, 1/2]; κ(max(ε₀, 1)) ≤ 1 for ε₀ = 10^−3, 1/2, 1, 7")
ht = [abs(H(half, 0, t) / t) for t in (mp.mpf("1e-4"), mp.mpf("1e-8"))]
W("analyticAt_Hg", rel(HM[SS[0]][0], mp.power(2, SS[0] / 2)) < TOL and H(half, 0, 0) == 1,
  ht[1] > 10 ** 7 and ht[1] > 1000 * ht[0], "x = 1/2, s = 0: Hg(0) = 1, |Hg(t)/t| = %s at t = 10^−8" %
  mp.nstr(ht[1], 5))
h0 = H(half, 0, 0)
sv2, yv2 = [], []
for e in (mp.mpf("1e-2"), mp.mpf("1e-3")):
    Iq, Ih = Iquad(half, 0, e), Ihyp(half, 0, e)
    sv2.append((abs(Iq - 2 * h0 * e) / e ** 2, abs(Iq - h0 * e) / e ** 2))
    yv2.append((abs(Ih - 2 * h0 * e) / e ** 2, abs(Ih - h0 * e) / e ** 2))
W("step_ii", sv2[1][0] < 2 * sv2[0][0] + 1, sv2[1][1] > 500, "x = 1/2, s = 0, N = 1: |2∫ − 2ε|/ε² = %s, |2∫ − ε|/ε² "
  "= %s at ε = 10^−3" % (mp.nstr(sv2[1][0], 4), mp.nstr(sv2[1][1], 4)))
W("y_watson", yv2[1][0] < 2 * yv2[0][0] + 1, yv2[1][1] > 500, "x = 1/2, s = 0, N = 1: R/ε² = %s; without the 2, %s "
  "at ε = 10^−3" % (mp.nstr(yv2[1][0], 4), mp.nstr(yv2[1][1], 4)))
print("FAIL" if fails else "PASS", "(%d failures; parts %s); mutate=%s" % (
    len(fails), sorted(set(p for p, _ in fails)), MUT or "none"))
sys.exit(1 if fails else 0)
