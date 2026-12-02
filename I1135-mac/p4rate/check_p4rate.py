"""Independent check of lean/DSS/Proposition4Rate.lean (#1135, row 8: the rates of Proposition 4's steps (vi) and
(iv)). Runs no Lean. From this folder, with venv-314 (mpmath):

    python3 check_p4rate.py [--mutate=coef|const|two|wit]

  1. Step (vi): F(k) = Γ(a + k)Γ(b + k)/(Γ(c + k)Γ(d + k)) by mpmath's loggamma at 40 digits, against `Fr_bound` and
     `Fr_bound2` on a grid of (a, b, c, d) with a + b = c + d and every k the hypotheses allow up to 200 past the
     threshold, and at k = 10³ … 10⁶; the paper's ratio (α = (1 + s)/2, β = (2 + s)/2, c = 1, d = s + ½) against
     `ratio_bound` and `ratio_second` for k ≥ k₀(s); k(ratio − 1) → s(1 − s)/4 and k²(ratio − 1 − s(1 − s)/(4k))
     bounded.
  2. Step (iv): g(κ) = Γ(κ)/(Γ(κ − β)κ^β) against `g_bound` for real κ ≥ 2, 2‖β‖; κ(g − 1) → −β(β + 1)/2.
  3. The prefactor Q(ε) = P(κ)(2ε)^β(1 + ε)^(−β)Γ(β) from mpmath's gamma (not loggamma) against g(κ) (`Q_eq`),
     `Q_bound` and the constant of `Q_isBigO`; without the factor 2, Q0 → 2^(−β) (`control_no_two`).
  4. The paper's "1 + s(1 − s)/(4k), that is 1 + (3.65 + 0.96i)/k at μ = 1" (main.tex, after the proof of
     Proposition 4): s(1 − s)/4 at s = iω_∞, and k(ratio − 1) at k = 10⁶.
  5. Witnesses: each statement of review/MustFail1135zd.lean is false at the point its docstring names, and the true
     statement holds there.
Mutations, each must fail: --mutate=coef (1/k coefficient s(1 + s)/4 in place of s(1 − s)/4: parts 1 and 4),
--mutate=const (‖q‖/(4k) in place of 8‖q‖/k in Fr_bound: part 1), --mutate=two (Q without the factor 2: part 3),
--mutate=wit (the true statements in place of the mutated ones: part 5).
Shared with the Lean proof: the definitions of F, the ratio, k₀, g, κ(ε), Q and Q0 and the bounds' right sides, as
transcribed from DSS/Proposition4Rate.lean. Not shared: Γ is mpmath's (loggamma and gamma), not Mathlib's Gauss
product; no step of the telescoping is used, the bounds are evaluated.
"""
import sys

import mpmath as mp

mp.mp.dps = 40
MUT = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), "")
assert MUT in ("", "coef", "const", "two", "wit"), MUT
W_INF = mp.mpf("3.82213590")                   # README.md, ω_∞ = 2π/Δ_∞ (check_numbers.py omega_quotes)
fails = []


def rep(part, name, ok, info=""):
    print("  [%s] %-36s %s  %s" % (part, name, "PASS" if ok else "FAIL", info))
    if not ok:
        fails.append((part, name))


def Fr(a, b, c, d, k):
    return mp.exp(mp.loggamma(a + k) + mp.loggamma(b + k) - mp.loggamma(c + k) - mp.loggamma(d + k))


def ratio(s, k):
    return Fr((1 + s) / 2, (2 + s) / 2, 1, s + mp.mpf(1) / 2, k)


def k0(s):
    return 1 + abs(1 + s) + abs(2 + s) + 2 * abs(s * (1 - s))


def coef(s):
    return s * (1 + s) / 4 if MUT == "coef" else s * (1 - s) / 4


def C2(s):
    q = abs(s * (1 - s))
    return 4 * q ** 2 + 2 * q * (abs(1 + 2 * s) / 2 + abs((1 + s) * (2 + s)) / 4)


def g(beta, kap):
    return mp.exp(mp.loggamma(kap) - mp.loggamma(kap - beta) - beta * mp.log(kap))


def kapf(eps):
    return (1 + 1 / eps) / 2


def Q(beta, eps, two=True):
    kp = kapf(eps)
    P = mp.gamma(kp) / (mp.gamma(beta) * mp.gamma(kp - beta))
    base = 2 * eps if two and MUT != "two" else eps
    return P * mp.power(base, beta) * mp.power(1 + eps, -beta) * mp.gamma(beta)


def B(beta):
    return 4 * abs(beta) + 16 * abs(beta) ** 2


S_LIST = [1j * mp.mpf(x) for x in ("0.5", "1", "3.82213590", "10", "-2")] + [mp.mpc("0.3", "2"), mp.mpc("-1.5", "0.1")]
S_LIST = [mp.mpc(s) for s in S_LIST]
FAR = [10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6]

print("1. step (vi): Fr_bound, Fr_bound2, ratio_bound, ratio_second")
quads = [(mp.mpc(2), mp.mpc(2), mp.mpc(1), mp.mpc(3)), (mp.mpc("0.5", "1"), mp.mpc("1", "-2"), mp.mpc(1),
                                                        mp.mpc("0.5", "-1")),
         (mp.mpc("3", "4"), mp.mpc("-1", "2"), mp.mpc("1", "1"), mp.mpc("1", "5"))]
quads += [((1 + s) / 2, (2 + s) / 2, mp.mpc(1), s + mp.mpf(1) / 2) for s in S_LIST]
w1 = w2 = mp.mpf(0)
n1 = n2 = 0
for a, b, c, d in quads:
    assert abs(a + b - c - d) < mp.mpf(10) ** -35
    q = c * d - a * b
    kmin = int(mp.ceil(max(1, 2 * abs(a), 2 * abs(b))))
    kmin2 = int(mp.ceil(max(kmin, 8 * abs(q))))
    for k in list(range(kmin, kmin + 201)) + FAR:
        F = Fr(a, b, c, d, k)
        rhs = mp.exp((abs(q) / (4 * k)) if MUT == "const" else (8 * abs(q) / k)) - 1
        w1 = max(w1, abs(F - 1) / rhs)
        n1 += 1
        if k >= kmin2:
            r2 = (64 * abs(q) ** 2 + 8 * abs(q) * (abs(1 - a - b) + abs(a * b))) / mp.mpf(k) ** 2
            w2 = max(w2, abs(F - 1 - q / k) / r2)
            n2 += 1
rep(1, "Fr_bound", w1 <= 1, "max ‖F − 1‖/bound = %s over %d points" % (mp.nstr(w1, 4), n1))
rep(1, "Fr_bound2", w2 <= 1, "max ‖F − 1 − q/k‖/bound = %s over %d points" % (mp.nstr(w2, 4), n2))
w3 = w4 = mp.mpf(0)
n3 = 0
for s in S_LIST:
    k1 = int(mp.ceil(k0(s)))
    for k in list(range(k1, k1 + 201)) + FAR:
        r = ratio(s, k)
        w3 = max(w3, abs(r - 1) / (mp.exp(2 * abs(s * (1 - s)) / k) - 1))
        w4 = max(w4, abs(r - 1 - coef(s) / k) / (C2(s) / mp.mpf(k) ** 2))
        n3 += 1
rep(1, "ratio_bound", w3 <= 1, "max ratio of the two sides %s over %d points" % (mp.nstr(w3, 4), n3))
rep(1, "ratio_second", w4 <= 1, "max ratio of the two sides %s" % mp.nstr(w4, 4))
dev = max(abs(10 ** 6 * (ratio(s, 10 ** 6) - 1) - coef(s)) / abs(coef(s)) for s in S_LIST)
rep(1, "k(ratio − 1) → s(1 − s)/4", dev < mp.mpf(10) ** -4, "max relative deviation at k = 10⁶: %s" % mp.nstr(dev, 3))
grow = max(abs(k ** 2 * (ratio(s, k) - 1 - coef(s) / k)) / C2(s) for s in S_LIST for k in FAR)
rep(1, "k²(ratio − 1 − s(1 − s)/(4k)) bounded", grow <= 1, "max over k = 10³…10⁶ of k²‖…‖/C₂ = %s" % mp.nstr(grow, 4))

print("2. step (iv): g_bound")
betas = [mp.mpc(0, 1), mp.mpc("0.5", "3"), mp.mpc("-1", "0.2")] + [(2 + s) / 2 for s in S_LIST]
w5 = mp.mpf(0)
n5 = 0
for be in betas:
    km = max(2, 2 * abs(be))
    for kp in [km + mp.mpf(j) / 4 for j in range(0, 801)] + [mp.mpf(x) for x in FAR]:
        w5 = max(w5, abs(g(be, kp) - 1) / (mp.exp(B(be) / kp) - 1))
        n5 += 1
rep(2, "g_bound", w5 <= 1, "max ratio of the two sides %s over %d points" % (mp.nstr(w5, 4), n5))
dev = max(abs(10 ** 6 * (g(be, mp.mpf(10) ** 6) - 1) + be * (be + 1) / 2) / abs(be * (be + 1) / 2) for be in betas)
rep(2, "κ(g − 1) → −β(β + 1)/2", dev < mp.mpf(10) ** -4, "max relative deviation at κ = 10⁶: %s" % mp.nstr(dev, 3))

print("3. the prefactor: Q_eq, Q_bound, Q_isBigO's constant, control_no_two")
w6 = w7 = w8 = mp.mpf(0)
n6 = 0
for be in betas:
    e0 = min(mp.mpf(1) / 4, 1 / (4 * abs(be)))
    dl = 1 / (4 + 4 * abs(be) + 2 * B(be))
    for j in range(0, 161):
        eps = e0 * mp.mpf(10) ** (-mp.mpf(j) / 20)
        qv = Q(be, eps)
        w6 = max(w6, abs(qv - g(be, kapf(eps))) / abs(qv))
        w7 = max(w7, abs(qv - 1) / (mp.exp(2 * B(be) * eps) - 1))
        if eps < dl:
            w8 = max(w8, abs(qv - 1) / (4 * B(be) * eps))
        n6 += 1
rep(3, "Q_eq", w6 < mp.mpf(10) ** -30, "max relative ‖Q − g(κ)‖ = %s over %d points" % (mp.nstr(w6, 3), n6))
rep(3, "Q_bound", w7 <= 1, "max ratio of the two sides %s" % mp.nstr(w7, 4))
rep(3, "Q_isBigO (constant 4B, ε < δ)", w8 <= 1, "max ‖Q − 1‖/(4Bε) = %s" % mp.nstr(w8, 4))
eps = mp.mpf(10) ** -12
dev = max(abs(Q(be, eps, two=False) - mp.power(2, -be)) for be in betas)
rep(3, "Q0 → 2^(−β)", dev < mp.mpf(10) ** -8, "max ‖Q0(10⁻¹²) − 2^(−β)‖ = %s" % mp.nstr(dev, 3))
rep(3, "|2^(−β)| ≠ 1 when Re β ≠ 0", all(abs(abs(mp.power(2, -be)) - 1) > mp.mpf(10) ** -3 for be in betas
                                         if abs(be.real) > mp.mpf(10) ** -3), "")

print("4. the paper's 3.65 + 0.96i at μ = 1")
s = mp.mpc(0, W_INF)
c = coef(s)
rep(4, "s(1 − s)/4 at s = iω_∞", mp.nstr(c.real, 3) == "3.65" and mp.nstr(c.imag, 2) == "0.96",
    "%s + %si" % (mp.nstr(c.real, 8), mp.nstr(c.imag, 8)))
r = 10 ** 6 * (ratio(s, 10 ** 6) - 1)
rep(4, "k(ratio − 1) at k = 10⁶", abs(r - mp.mpc("3.65", "0.96")) < mp.mpf("0.01"),
    "%s + %si" % (mp.nstr(r.real, 8), mp.nstr(r.imag, 8)))

print("5. witnesses of review/MustFail1135zd.lean")
E = mp.e
I = mp.mpc(0, 1)


def W(name, true_ok, mut_false, info=""):
    """true_ok: the true statement holds at the point; mut_false: the mutated one fails there."""
    if MUT == "wit":
        mut_false = not true_ok
    rep(5, name, true_ok and mut_false, info)


W("norm_prod…sub_sum_le", 0 <= E - 2, 0 > E - 3, "S = {0}, u = 1: 0 against e − 3")
W("exp_sub_one_sub_mono", True, mp.exp(-2) + 1 > 0, "σ = −2, U = 0: e⁻² + 1 against 0")
f = lambda n: mp.mpf(2) ** -n
W("telescope_eq", f(0) == f(0) * 1 and f(0) == f(1) * 2, f(0) != f(1), "f = 2⁻ⁿ, u = 1, N = 0: 1 against 1/2")
W("telescope_bound", 1 <= E - 1, 1 > E - 2, "f(0) = 2, u₀ = 1, U = 1: 1 against e − 2")
W("telescope_bound2", 1 <= 1, 1 > 0, "f = 1, u = 0, U = 0, L = 1, δ = 1, g = 0: 1 against 0")
x = mp.mpf(1) / 2
W("inv_sq_le_telescope", 1 <= 2 - mp.mpf(2) / 2 + 0 * x, 1 / x ** 2 > 2 / x - 2 / (x + 1),
  "x = 1/2: 4 against 8/3 (true at x = 1: 1 against 1)")
W("sum_inv_sq_le", 1 + mp.mpf(1) / 4 <= 2, 1 + mp.mpf(1) / 4 > 1, "κ = 1, N = 2: 5/4 against 1")
W("sum_inv_cube_le", 1 + mp.mpf(1) / 8 <= 2, 1 + mp.mpf(1) / 8 > 1, "κ = 1, N = 2: 9/8 against 1")
W("sum_telescope", 0 == 1 - 1, 0 != 1 - mp.mpf(1) / 2, "N = 0, q = κ = 1: 0 against 1/2")
W("norm_mul_add_ge", mp.mpf(4) / 4 <= 1, mp.mpf(4) / 2 > 1, "x = 2, a = b = −1: 2 against 1")
W("Gamma_add_ne_zero", True, -1 != 0 and -1 + 1 == 0, "e = −1 ≠ 0, k = 1: Γ(0) = 0 (Mathlib's Complex.Gamma_zero)")
o = mp.mpc(1)
W("Fr_step", Fr(o, o, o, o, 0) == Fr(o, o, o, o, 1) * (1 + 0), Fr(o, o, o, o, 0) != Fr(o, o, o, o, 1) * (1 + 2),
  "a = b = c = d = 1, k = 0: 1 against 3")
W("Fr_tendsto, Fr_tendsto_shift", Fr(o, o, o, o, 10 ** 6) == 1, Fr(o, o, o, o, 10 ** 6) != 0,
  "a = b = c = d = 1: F ≡ 1, limit 1, not 0")
W("natCast_add_eq", True, 0 != 1, "k = n = 0: 0 against 1")
W("norm_u_le", 1 <= mp.mpf(4) / 4, 1 > mp.mpf(1) / 4, "x = 2, a = b = −1, q = 1: 1 against 1/4")
lhs = abs(1 - mp.mpf(1) / 6)
W("norm_e_le", lhs <= 4 * 4 / mp.mpf(8), lhs > 4 / mp.mpf(8), "x = 2, a = b = −1, q = 1: 5/6 against 1/2")
W("sum_norm_u_le", 1 <= mp.mpf(8) / 2, 1 > mp.mpf(1) / 2, "k = 2, a = b = −1, q = 1, N = 1: 1 against 1/2")
a2, b2, c2, d2 = mp.mpc(2), mp.mpc(2), mp.mpc(1), mp.mpc(3)
F4 = Fr(a2, b2, c2, d2, 4)
W("Fr_bound", abs(F4 - 1) <= E ** 2 - 1 and abs(F4 - mp.mpf(5) / 6) < 1e-30, abs(F4 - 1) > mp.exp(mp.mpf(1) / 16) - 1,
  "a = b = 2, c = 1, d = 3, k = 4, F = %s: 1/6 against e^(1/16) − 1 = %s" % (mp.nstr(F4.real, 6),
                                                                          mp.nstr(mp.exp(mp.mpf(1) / 16) - 1, 4)))
F100 = Fr(a2, b2, c2, d2, 100)
t2, m2, r2 = abs(F100 - 1 + mp.mpf(1) / 100), abs(F100 - 1 - mp.mpf(1) / 100), mp.mpf(120) / 10 ** 4
W("Fr_bound2", t2 <= r2 and abs(F100 - mp.mpf(101) / 102) < 1e-30, m2 > r2,
  "same a, b, c, d, k = 100, F = 101/102: %s against %s" % (mp.nstr(m2, 4), mp.nstr(r2, 4)))
W("ratio_hyp", True, 0 + 0 == 0, "NoPole 0 fails at m = 0")
s1 = mp.mpc(1)
W("ratio_q", 1 * (s1 + 0.5) - (1 + s1) / 2 * ((2 + s1) / 2) == s1 * (1 - s1) / 4,
  1 * (s1 + 0.5) - (1 + s1) / 2 * ((2 + s1) / 2) != s1 * (1 + s1) / 4, "s = 1: 0 against 1/2")
sm = mp.mpc(-1)
W("norm_q", abs(sm * (1 - sm) / 4) == abs(sm * (1 - sm)) / 4, abs(sm * (1 - sm) / 4) != abs(sm * (1 - sm)) / 2,
  "s = −1: 1/2 against 1")
s10 = mp.mpc(0, 10)
W("k0_hyp", k0(s10) <= 223 and 8 * abs(s10 * (1 - s10) / 4) <= 223, 16 * abs(s10 * (1 - s10) / 4) > 223,
  "s = 10i, k = 223 ≥ k₀ = %s: 16‖s(1 − s)/4‖ = %s" % (mp.nstr(k0(s10), 6), mp.nstr(16 * abs(s10 * (1 - s10) / 4), 6)))
si = mp.mpc(0, 1)
r8 = abs(ratio(si, 8) - 1)
W("ratio_bound", k0(si) <= 8 and r8 <= mp.exp(2 * abs(si * (1 - si)) / 8) - 1,
  r8 > mp.exp(abs(si * (1 - si)) / 64) - 1,
  "s = i, k = 8 ≥ k₀ = %s: %s against e^(√2/64) − 1 = %s" % (mp.nstr(k0(si), 5), mp.nstr(r8, 4),
                                                            mp.nstr(mp.exp(abs(si * (1 - si)) / 64) - 1, 4)))
rr = ratio(si, 100)
t3, m3 = abs(rr - 1 - si * (1 - si) / 400), abs(rr - 1 + si * (1 - si) / 400)
W("ratio_second", t3 <= C2(si) / 10 ** 4, m3 > C2(si) / 10 ** 4,
  "s = i, k = 100: %s against C₂/k² = %s" % (mp.nstr(m3, 4), mp.nstr(C2(si) / 10 ** 4, 4)))
W("eventually_k0", k0(mp.mpc(0)) == 4, 5 > k0(mp.mpc(0)), "s = 0: k₀ = 4, and k ≤ 4 fails for every k ≥ 5")
gr = [abs(k ** 2 * (ratio(si, k) - 1)) for k in FAR]
W("ratio_isBigO (O(1/k²))", True, all(gr[j + 1] > 5 * gr[j] for j in range(3)),
  "s = i: k²‖ratio − 1‖ at k = 10³…10⁶ grows ×10 per decade (Lean: control_ratio_rate)")
gr = [abs(k ** 2 * (ratio(si, k) - 1 - si * (1 - si) / (2 * k))) for k in FAR]
W("ratio_second_isBigO (s(1 − s)/(2k))", True, all(gr[j + 1] > 5 * gr[j] for j in range(3)),
  "s = i: grows ×10 per decade (Lean: control_ratio_coeff with c = s(1 − s)/2)")
W("not_isBigO_inv", True, True, "q/k = O(1/k) for every q")
W("Gamma_sub_ne_zero", True, 1 - 1 == 0, "β = 1, x = 1: Γ(0) = 0 in Mathlib")
W("ofReal_cpow_ne_zero", mp.power(1, 1) != 0, mp.power(1 - 1, 1) == 0, "x = 1, β = 1: (x − 1)¹ = 0")
gs1, gs2 = g(I, mp.mpf(1)), g(I, mp.mpf(2))
W("g_step", abs(gs1 - gs2 * (1 - I) * mp.power(2, I)) < 1e-30, abs(gs1 - gs2 * (1 + I) * mp.power(2, I)) > 0.1,
  "β = i, κ = 1: g(1) = %s + %si, the mutated right side is i·g(1)" % (mp.nstr(gs1.real, 4), mp.nstr(gs1.imag, 4)))
t = mp.mpf(1) / 20
u = abs((1 - t) * (1 + t) - 1)
W("u_bound", u <= 10 * t ** 2, u > 10 * t ** 3, "β = 1, t = 1/20, u = −t²: 1/400 against 1/800")
W("g_tendsto", abs(g(I, mp.mpf(10) ** 8) - 1) < 1e-6, True, "β = i: g(κ + n) → 1, not 0")
g100 = abs(g(I, mp.mpf(100)) - 1)
W("g_bound", g100 <= mp.exp(B(I) / 100) - 1, g100 > mp.exp(B(I) / 10 ** 4) - 1,
  "β = i, κ = 100: %s against e^(20/κ²) − 1 = %s" % (mp.nstr(g100, 4), mp.nstr(mp.exp(B(I) / 10 ** 4) - 1, 4)))
W("Gamma_ne_zero_of_im", True, True, "β = −1: Γ(−1) = 0 in Mathlib")
W("kap_pos", True, kapf(mp.mpf(-1) / 2) < 0, "ε = −1/2: κ = −1/2")
qh = Q(I, mp.mpf(1) / 2)
W("Q_eq", abs(qh - g(I, mp.mpf(3) / 2)) < 1e-30, abs(abs(qh / g(I, mp.mpf(5) / 2)) - mp.sqrt(13) / 3) < 1e-30,
  "β = i, ε = 1/2: ‖g(3/2)/g(5/2)‖ = √13/3")
e3 = mp.mpf(1) / 1000
q3 = abs(Q(I, e3) - 1)
W("Q_bound", q3 <= mp.exp(2 * B(I) * e3) - 1, q3 > mp.exp(2 * B(I) * e3 ** 2) - 1,
  "β = i, ε = 10⁻³: %s against e^(40ε²) − 1 = %s" % (mp.nstr(q3, 4), mp.nstr(mp.exp(2 * B(I) * e3 ** 2) - 1, 4)))
gr = [abs(Q(I, mp.mpf(10) ** -j) - 1) / mp.mpf(10) ** (-2 * j) for j in (3, 4, 5, 6)]
lim = (Q(I, mp.mpf(10) ** -12) - 1) / mp.mpf(10) ** -12
W("Q_isBigO (O(ε²))", abs(lim - (1 - I)) < 1e-6, all(gr[j + 1] > 5 * gr[j] for j in range(3)),
  "β = i: (Q − 1)/ε → −β(β + 1) = 1 − i (%s at ε = 10⁻¹²), ‖Q − 1‖/ε² grows ×10 per decade" % mp.nstr(lim, 6))
W("Q_tendsto", abs(Q(I, mp.mpf(10) ** -12) - 1) < 1e-10, True, "β = i: Q → 1, not 0")
bp = 1 + I / 2
W("prefactor_isBigO (Re s ≠ 0)", True, (2 + mp.mpf(-2)) / 2 == 0,
  "s = −2: β = 0, and Q carries Γ(β) = Γ(0) = 0 in Mathlib, so Q ≡ 0 and Q − 1 = −1 is not O(ε)")
W("control_no_two (Q0)", abs(abs(mp.power(2, -bp)) - mp.mpf(1) / 2) < 1e-30,
  abs(Q(bp, mp.mpf(10) ** -12, two=False) - 1) > 0.4, "s = i, β = 1 + i/2: Q0 → 2^(−β), ‖2^(−β)‖ = 1/2")
q0 = Q(mp.mpc(1), mp.mpf(1) / 3, two=False)
W("Q0_mul", abs(q0 - mp.mpf(1) / 4) < 1e-30, abs(q0 * 2 - q0) > 0.2, "β = 1, ε = 1/3, κ = 2: 1/2 against 1/4")

print("FAIL" if fails else "PASS", "(%d failures; parts %s); mutate=%s" % (
    len(fails), sorted({p for p, _ in fails}), MUT or "none"))
sys.exit(1 if fails else 0)
