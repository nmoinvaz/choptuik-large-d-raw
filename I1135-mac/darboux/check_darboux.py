"""Independent check of lean/DSS/DarbouxCoeff.lean and DarbouxH.lean (#1135, FORMAL.md row 8): Darboux's theorem and
step (iii) of Proposition 4, at 90 digits.

    python3 check_darboux.py [--mutate=drop|shift|branch|wit] [--lean=DIR]      (exit 0 iff every part passes)

DIR is a checkout's lean/ folder, which holds review/MustFail1135zp.lean and zq.lean; the default is two folders above
this file, as in lean/scratch1135/darboux.

(1) `darboux`, planted: the coefficients f_m of f = (1 − t/a)^{−α}(1 − t/b)^{−α}E, E = e^{t/3}/(1 − t/3), by Cauchy
    products of the three series, against the theorem's two terms, for (a, b) = (1, i) and (2e^{0.3i}, 2e^{2.5i}) and
    α = 1/2 and 0.3 + 0.4i. ρ_m = |f_m − main_m| R^m m^{2 − Re α}.
(2) The constants: `hcl` (transcribed) against Hg((1 − ε)τ_ℓ) ε^α at ε = 10⁻³⁵, with Hg from its definition with
    principal logarithms (`h_limit` says the limit is hcl); relative gap ≤ 10⁻³⁰.
(3) `step_iii`: the Taylor coefficients H_m of Hg at 0 to m = 200 by series arithmetic (e^{−2t}, q, w, then Log by
    ∫f′/f from Log q(0) = ln 2 and Log w(0) = 0, then exp by m E_m = Σ k S_k E_{m−k}), at 90 and 110 digits (relative
    gap ≤ 10⁻³⁰), against the formula with h_ℓ = hcl and Ring.choose(α + m − 1, m) as the product
    (α + m − 1)⋯α/m!; ρ_m = |H_m − main_m| |τ₀|^m m^{2 − Re α}. Points x = 0.5 (Φ ≈ −0.549) and 0.9 (Φ ≈ 0.725), with
    s = iω∞ (README) and s = −0.5 + 0.7i, and x = 0.5, s = 0 for the witnesses.
(4) `step_iii_paper`: Γ(α + m)/(Γ(α) m!) (mpmath Γ) against the product of (3) (`choose_eq_Gamma`, relative gap
    ≤ 10⁻³⁰), and δ_ℓ = r_m/(2T_ℓ) with T_ℓ = `term`, the choice of the Lean proof (`delta_bound`): m max|δ_ℓ| bounded.
(5) Each statement of review/MustFail1135zp.lean and zq.lean is false at the point its docstring names, and the true
    statement holds there (or its hypotheses fail); the tested names are exactly the files' breaks.
Criterion of (1), (3), (4), fixed before the run: max ρ over m ∈ [100, 200] < 2 max ρ over m ∈ [25, 50]. A remainder
of the stated order keeps ρ bounded; one larger by a factor m grows by about 4 between the windows.
Mutations: drop (the ℓ = −1 term, and b's term in (1), left out: (1), (3), (4) must fail; at s = iω∞ part (3) cannot
see it by m = 200, since there |h₋₁/h₀| ≈ e^{−πω∞} and the left-out term is far below the remainder's constant, which
the output prints), shift (Ring.choose(α + m, m) in place of Ring.choose(α + m − 1, m): (1), (3), (4) must fail),
branch (e^{2πiα}h₀ in place of h₀: (1)–(4) must fail), wit (each mutated statement judged by its true statement's
test: (5) must fail).
Shared with the Lean: the definitions of Hg, hcl, τ, Φ, w, q, `dslope` and `wq` as transcribed from Proposition4.lean
and DarbouxH.lean, and the principal branches of log and powers (mpmath's arg in (−π, π], as Mathlib's). Not shared:
the series arithmetic (no Mathlib power series), mpmath's Γ, and none of the proof (the λ, μ identity, the Dec classes,
the boundary sums)."""
import os
import re
import sys

import mpmath as mp

MUT = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), "")
assert MUT in ("", "drop", "shift", "branch", "wit"), MUT
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--lean=")),
                            os.path.join(HERE, "..", "..")))
REVIEW = {s: open(os.path.join(ROOT, "review", "MustFail1135%s.lean" % s), encoding="utf-8").read() for s in ("zp", "zq")}
mp.mp.dps = 90
I = mp.mpc(0, 1)
N = 200
W_INF = "3.82213590"                                                          # README, ω∞
fails = []


def rep(part, name, ok, info=""):
    print("  [%s] %-34s %s  %s" % (part, name, "PASS" if ok else "FAIL", info))
    if not ok:
        fails.append((part, name))


def choose(r, m):
    """Ring.choose(r, m) over a field: r(r − 1)⋯(r − m + 1)/m!."""
    out = mp.mpf(1)
    for j in range(m):
        out *= r - j
    return out / mp.factorial(m)


def windows(rho):
    """max ρ over m ∈ [100, 200] and over [25, 50]."""
    return max(rho[m] for m in range(100, 201)), max(rho[m] for m in range(25, 51))


def smul(a, b):
    return [sum((a[k] * b[n - k] for k in range(n + 1)), mp.mpf(0)) for n in range(len(a))]


def slog(f):
    """Principal Log of a series with f₀ > 0: ln f₀ + ∫ f′/f."""
    assert mp.im(f[0]) == 0 and mp.re(f[0]) > 0
    n = len(f)
    g = []
    for k in range(n - 1):
        g.append(((k + 1) * f[k + 1] - sum((f[j] * g[k - j] for j in range(1, k + 1)), mp.mpf(0))) / f[0])
    return [mp.log(mp.re(f[0]))] + [g[k - 1] / k for k in range(1, n)]


def sexp(S):
    E = [mp.exp(S[0])]
    for k in range(1, len(S)):
        E.append(sum((j * S[j] * E[k - j] for j in range(1, k + 1)), mp.mpf(0)) / k)
    return E


# The definitions of Proposition4.lean, transcribed.
def Phi(x):
    return mp.log(x) - mp.log(1 - x ** 2) / 2


def tau(x, l):
    return Phi(x) - I * mp.pi * (l + mp.mpf(1) / 2)


def w(x, t):
    return 1 - x ** 2 + x ** 2 * mp.exp(-2 * t)


def q(t):
    return (1 - mp.exp(-2 * t)) / t if t != 0 else mp.mpf(2)


def Hg(x, s, t):
    return mp.exp((1 + s) * t + s / 2 * mp.log(q(t)) - (1 + s) / 2 * mp.log(w(x, t)))


def hcl(x, s, l):
    return mp.exp((1 + s) * tau(x, l) - s / 2 * (2 * mp.log(x) + mp.log(tau(x, l)))
                  - (1 + s) / 2 * (mp.log(2 * (1 - x ** 2)) + mp.log(-tau(x, l))))


def dslope(f, a, b):
    """Mathlib's dslope f a b for b ≠ a: (f b − f a)/(b − a)."""
    assert b != a
    return (f(b) - f(a)) / (b - a)


def wq(x, t):
    return dslope(lambda y: dslope(lambda z: w(x, z), tau(x, 0), y), tau(x, -1), t)


def hg_series(x, s, n):
    e2 = [mp.power(-2, k) / mp.factorial(k) for k in range(n + 2)]
    qs = [-e2[k + 1] for k in range(n + 1)]
    ws = [1 - x ** 2 + x ** 2 * e2[0]] + [x ** 2 * e2[k] for k in range(1, n + 1)]
    Lq, Lw = slog(qs), slog(ws)
    S = [s / 2 * Lq[k] - (1 + s) / 2 * Lw[k] for k in range(n + 1)]
    S[1] += 1 + s
    return sexp(S)


def main_terms(k0, k1, c0, c1, al, m, mut=MUT):
    """k₀ choose c₀^{−m} + k₁ choose c₁^{−m}, choose = Ring.choose(α + m − 1, m), as the mutation changes it."""
    ch = choose(al + m, m) if mut == "shift" else choose(al + m - 1, m)
    k0 = k0 * mp.exp(2 * mp.pi * I * al) if mut == "branch" else k0
    out = k0 * ch * mp.power(c0, -m)
    if mut != "drop":
        out += k1 * ch * mp.power(c1, -m)
    return out


def bin_series(a, al, n):
    return [mp.rf(al, k) / mp.factorial(k) * mp.power(a, -k) for k in range(n + 1)]


def planted(a, b, al, R, E, Es, mut=MUT):
    """ρ_m of `darboux` for f = (1 − t/a)^{−α}(1 − t/b)^{−α}E; main as in the theorem."""
    f = smul(smul(bin_series(a, al, N), bin_series(b, al, N)), Es)
    kb = mp.power(1 - b / a, -al) * E(b)
    ka = mp.power(1 - a / b, -al) * E(a)
    rho = [mp.mpf(0)] + [abs(f[m] - main_terms(ka, kb, a, b, al, m, mut)) * R ** m * mp.power(m, 2 - mp.re(al))
                         for m in range(1, N + 1)]
    return rho


print("part 1: Darboux's theorem, planted (E = e^{t/3}/(1 − t/3))")
E1 = lambda t: mp.exp(t / 3) / (1 - t / 3)                                    # noqa: E731
E1s = [mp.power(3, -n) * sum(1 / mp.factorial(k) for k in range(n + 1)) for n in range(N + 1)]
for (a, b, R, lab) in ((mp.mpf(1), I, 1, "a = 1, b = i"),
                       (2 * mp.expj(mp.mpf("0.3")), 2 * mp.expj(mp.mpf("2.5")), 2, "a = 2e^{0.3i}, b = 2e^{2.5i}")):
    for al in (mp.mpf(1) / 2, mp.mpc("0.3", "0.4")):
        hi, lo = windows(planted(a, b, al, R, E1, E1s))
        rep(1, "%s, α = %s" % (lab, mp.nstr(al, 3)), hi < 2 * lo,
            "max ρ on [100, 200] %s, on [25, 50] %s" % (mp.nstr(hi, 6), mp.nstr(lo, 6)))

PTS = [("0.5", ("0", W_INF)), ("0.5", ("-0.5", "0.7")), ("0.9", ("0", W_INF)), ("0.9", ("-0.5", "0.7")),
       ("0.5", ("0", "0"))]


def point(xs, ss):
    return mp.mpf(xs), mp.mpc(mp.mpf(ss[0]), mp.mpf(ss[1]))


print("part 2: the constants hcl against the limit along the ray")
for xs, ss in PTS:
    x, s = point(xs, ss)
    al = (1 + s) / 2
    for l in (0, -1):
        eps = mp.mpf(10) ** -35
        lim = Hg(x, s, (1 - eps) * tau(x, l)) * mp.power(eps, al)
        h = hcl(x, s, l)
        if MUT == "branch" and l == 0:
            h *= mp.exp(2 * mp.pi * I * al)
        g = abs(lim - h) / abs(h)
        rep(2, "x = %s, s = %s, ℓ = %d" % (xs, mp.nstr(s, 4), l), g <= mp.mpf(10) ** -30, "gap %s" % mp.nstr(g, 3))

print("part 3: step_iii, H_m against the formula to m = %d" % N)
RHO = {}
for xs, ss in PTS:
    x, s = point(xs, ss)
    H = hg_series(x, s, N)
    with mp.workdps(110):
        x2, s2 = point(xs, ss)
        H2 = hg_series(x2, s2, N)
    gap = max(abs(H[m] - H2[m]) / abs(H2[m]) for m in range(N + 1))
    al = (1 + s) / 2
    t0, t1 = tau(x, 0), tau(x, -1)
    h0, h1 = hcl(x, s, 0), hcl(x, s, -1)
    r = [mp.mpf(0)] + [H[m] - main_terms(h0, h1, t0, t1, al, m) for m in range(1, N + 1)]
    rho = [abs(r[m]) * abs(t0) ** m * mp.power(m, 2 - mp.re(al)) if m else mp.mpf(0) for m in range(N + 1)]
    RHO[(xs, ss)] = (H, r, rho)
    hi, lo = windows(rho)
    rep(3, "x = %s, s = %s" % (xs, mp.nstr(s, 4)), gap <= mp.mpf(10) ** -30 and hi < 2 * lo,
        "90 against 110 digits %s; max ρ on [100, 200] %s, on [25, 50] %s; |τ₀| %s; |h₋₁/h₀| %s; ℓ = −1 term in ρ units at "
        "m = 200 %s" % (mp.nstr(gap, 3), mp.nstr(hi, 6), mp.nstr(lo, 6), mp.nstr(abs(t0), 6), mp.nstr(abs(h1 / h0), 3),
                        mp.nstr(abs(h1 * choose(al + N - 1, N)) * mp.power(N, 2 - mp.re(al)), 3)))

print("  part 3: largest ratio of max ρ on [100, 200] to max ρ on [25, 50] over the points: %s"
      % mp.nstr(max(windows(v[2])[0] / windows(v[2])[1] for v in RHO.values()), 4))
print("part 4: step_iii_paper, Γ(α + m)/(Γ(α) m!) and δ_ℓ = r_m/(2T_ℓ)")
for xs, ss in PTS:
    x, s = point(xs, ss)
    al = (1 + s) / 2
    H, r, _ = RHO[(xs, ss)]
    gg = max(abs(mp.gamma(al + m) / (mp.gamma(al) * mp.factorial(m)) - choose(al + m - 1, m))
             / abs(choose(al + m - 1, m)) for m in range(N + 1))
    T = {l: [hcl(x, s, l) * mp.gamma(al + m) / (mp.gamma(al) * mp.factorial(m)) * mp.power(tau(x, l), -m)
             for m in range(N + 1)] for l in (0, -1)}
    md = [mp.mpf(0)] + [m * max(abs(r[m] / (2 * T[0][m])), abs(r[m] / (2 * T[-1][m]))) for m in range(1, N + 1)]
    ident = max(abs(T[0][m] * (1 + r[m] / (2 * T[0][m])) + T[-1][m] * (1 + r[m] / (2 * T[-1][m])) - H[m]) / abs(H[m])
                for m in range(1, N + 1))
    hi, lo = windows(md)
    rep(4, "x = %s, s = %s" % (xs, mp.nstr(s, 4)), gg <= mp.mpf(10) ** -30 and ident <= mp.mpf(10) ** -30 and hi < 2 * lo,
        "Γ form %s; identity %s; max m|δ| on [100, 200] %s, on [25, 50] %s"
        % (mp.nstr(gg, 3), mp.nstr(ident, 3), mp.nstr(hi, 6), mp.nstr(lo, 6)))

print("part 5: the mutated statements at their points")
W = {}


def Wt(name, true_ok, mut_false, info=""):
    """true_ok: the true statement holds at the point (or its hypothesis fails); mut_false: the mutated one fails."""
    if MUT == "wit":
        mut_false = not true_ok
    W[name] = bool(true_ok) and bool(mut_false)
    rep(5, name, W[name], info)


def grows(vals, f=2):
    return all(v2 > f * v1 for v1, v2 in zip(vals, vals[1:]))


TOL = mp.mpf(10) ** -60
half = mp.mpf(1) / 2
A = lambda c, n: mp.rf(c, n) / mp.factorial(n)                                # noqa: E731
Rf = lambda c, n: mp.gamma(c + n + 1) / (mp.factorial(n) * mp.power(n, c))   # noqa: E731  Proposition4.R
# DarbouxCoeff
Wt("not_neg_nat", all(2 - 1 + m != 0 for m in range(50)) and 2 != -2, not (2 != 2), "c = k = 2")
a52 = A(half, 2)
Wt("A_eq_R", abs(a52 - Rf(half - 1, 2) * mp.power(2, half - 1) / mp.gamma(half)) < TOL,
   abs(a52 - Rf(half - 1, 2) * mp.power(2, half) / mp.gamma(half)) > 0.1,
   "c = 1/2, n = 2: A %s, mutated %s" % (mp.nstr(a52, 5), mp.nstr(Rf(half - 1, 2) * mp.power(2, half) / mp.gamma(half), 5)))
Wt("norm_A_eq", abs(abs(a52) - abs(Rf(half - 1, 2)) * mp.power(2, -half) / abs(mp.gamma(half))) < TOL,
   abs(abs(a52) - abs(Rf(half - 1, 2)) * mp.power(2, half) / abs(mp.gamma(half))) > 0.1, "c = 1/2, n = 2")
NS = [10, 100, 1000, 10000]
Wt("A_upper", all(abs(A(half, n)) * mp.power(n, half) < 1 for n in NS), grows([abs(A(half, n)) * mp.power(n, 1.5) for n in NS], 5),
   "c = 1/2: ‖A‖n^{3/2} at n = 10..10⁴ %s" % [mp.nstr(abs(A(half, n)) * mp.power(n, 1.5), 4) for n in NS])
Wt("A_lower", all(abs(A(half, n)) * mp.power(n, half) > 0.5 for n in NS),
   grows([1 / (abs(A(half, n)) * mp.power(n, -half)) for n in NS], 5),
   "c = 1/2: ‖A‖n^{−1/2} %s" % [mp.nstr(abs(A(half, n)) * mp.power(n, -half), 4) for n in NS])
Wt("one_le_succ", 1 <= 0 + 1, not (2 <= 0 + 1), "n = 0")
Wt("Dec.C_nonneg", 0 <= 0, not (0 < 0), "c = 0, C = 0")
Wt("Dec.mono", not (1 <= 0), 0 <= 1 and all(1 * 1 ** n <= 1 * (n + 1) ** 0 for n in NS) and grows([mp.mpf(n + 1) for n in NS], 5),
   "R = 1, σ = 0, σ′ = 1, c = 1: the true σ′ ≤ σ fails; Dec 1 0 holds with C = 1; Dec 1 1 needs n + 1 ≤ C")
Wt("Dec.add", 2 <= 2 * 1, grows([2 * mp.mpf(n + 1) for n in NS], 5),
   "R = 1, σ = 0, c = d = 1: c + d in class 0 with C = 2; class 1 needs 2(n + 1) ≤ C")
Wt("Dec.const_mul", True, grows([mp.mpf(n + 1) for n in NS], 5), "R = 1, c = 1, k = 1")
hs = [mp.fsum(1 / mp.mpf(k) for k in range(1, n + 1)) for n in NS]
Wt("summable_succ_rpow", True, all(b2 - b1 > 2 for b1, b2 in zip(hs, hs[1:])),
   "σ = 1: partial sums %s" % [mp.nstr(v, 5) for v in hs])
Z2 = mp.zeta(2)
Wt("sum_antidiag_le", 1 <= Z2, not (1 <= Z2 - 1), "σ = 2, n = 0: 1 against Z(2) − 1 = %s" % mp.nstr(Z2 - 1, 5))
Wt("sum_antidiag_le'", 1 <= Z2, not (1 <= Z2 - 1), "σ = 2, n = 0")
Wt("pair_bound", 1 <= mp.power(1, -2) * 2, not (1 <= mp.power(2, -2) * 2), "x = y = 1, σ = 2: 1 against 1/2")
conv = lambda n: mp.fsum(mp.power((k + 1) * (n - k + 1), -half) for k in range(n + 1))  # noqa: E731
cv = [conv(n) * mp.sqrt(n + 1) for n in (10, 100, 1000)]
Wt("Dec.mul", True, grows(cv, 2), "σ = 1/2: (n + 1)^{1/2}(g·v)_n at n = 10, 100, 1000 %s; (g·v)_1000 = %s (→ π)"
   % ([mp.nstr(v, 5) for v in cv], mp.nstr(conv(1000), 5)))
hs2 = [mp.fsum(mp.power(k + 1, -half) for k in range(n)) for n in NS]
Wt("Dec.summable_norm", True, grows(hs2, 2), "σ = 1/2: partial sums of (k + 1)^{−1/2} %s" % [mp.nstr(v, 5) for v in hs2])
Wt("tail_succ", 0 == 0 + 0, 0 != 1 + 0, "g = (1, 0, …), b = 1, n = 0: tail 0; g₀b⁰ + tail₁ = 1")
Wt("tsum_eq_tail", 1 == 1 + 0, 1 != 0, "g = (1, 0, …), b = 1")
Wt("quot_identity", 0 == 1 - 1, 0 != 1 + 1, "g = (1, 0, …), b = 1: quotient 0")
tl = [mp.zeta(1.5, n + 2) * (n + 1) for n in NS]
Wt("Dec.quot_dec", True, grows(tl, 2), "σ = 3/2, s = 1: (n + 1)Σ_{k>n}(k + 1)^{−3/2} %s" % [mp.nstr(v, 5) for v in tl])
Wt("A_zero", A(mp.mpf(2), 0) == 1, A(mp.mpf(2), 0) != 0, "c = 2")
Wt("A_pascal", A(1, 1) - A(1, 0) == A(0, 1), A(1, 1) - A(1, 0) != A(2, 1), "c = 1, n = 0: 0 against A(2, 1) = 2")
Wt("Bin_pascal", A(1, 1) - A(1, 0) == A(0, 1), A(1, 1) - A(1, 0) != A(2, 1), "a = c = 1, coefficient 1: 0 against 2")
bn = [abs(A(half, n)) * mp.power(n + 1, 1.5) for n in NS]
Wt("Dec.bin", max(abs(A(half, n)) * mp.power(n + 1, half) for n in NS) < 1, grows(bn, 5), "a = R = 1, c = 1/2: A(1/2, n)(n + 1)^{3/2} %s" % [mp.nstr(v, 4) for v in bn])
sb = mp.nsum(lambda n: A(1, int(n)) * mp.power(half, n), [0, mp.inf])
Wt("Ser.bin", abs(sb - mp.power(1 - half, -1)) < TOL, abs(sb - mp.power(1 - half, 1)) > 1, "t = 1/2: sum %s" % mp.nstr(sb, 5))
Wt("Ser.mul", 1 * 1 == 1, 1 != 1 + 1, "u = v = F = G = 1, t = 0")
Wt("Ser.coeff_eq", 1 == 1, 1 != 0, "F = 1, n = 0")
Wt("holo_ser_dec", True, grows([mp.mpf(n + 1) for n in NS], 5), "R = R′ = 1, E = 1/(1 − t): coefficients 1, class 1 fails")
eta = mp.altzeta(half)
f5 = mp.nsum(lambda n: (-half) ** n / mp.sqrt(n + 1), [0, mp.inf])
abs_ps = [mp.fsum(1 / mp.sqrt(k + 1) for k in range(n)) for n in NS]
Wt("Ser.boundary", True, abs(eta - (1 - mp.sqrt(2)) * mp.zeta(half)) < TOL and eta > half and grows(abs_ps, 2)
   and abs(f5 + mp.polylog(half, -half) / half) < mp.mpf(10) ** -25,
   "F(1) = η(1/2) = %s ≠ 0 = tsum (Σ‖c_k‖ diverges: %s); F(1/2) by the series %s" % (mp.nstr(eta, 7), [mp.nstr(v, 4) for v in abs_ps], mp.nstr(f5, 6)))
Wt("not_int", not (1 < 1), not (1 != 1), "x = k = 1")
Wt("hc_sub", not (1 < 1), 1 - 0 - 1 + 0 == 0, "α = 1, j = m = 0")
Wt("one_sub_mem_slitPlane", not (1 != 1), 1 - 1 == 0, "z = 1")
lc = lambda e: mp.power(mp.mpf(1) / 2, e) * mp.power(2, 3)                    # noqa: E731
Wt("lam_cube", abs(lc(3) - 1) < TOL, abs(lc(2) - 1) > half, "a = 1, b = −1, α = 0: %s against 1" % mp.nstr(lc(2), 3))
from fractions import Fraction as Fr                                          # noqa: E402
L_, M_ = Fr(1, 2), Fr(1, 2)
Ua = Ub = Eps = Da = Db = Fr(1)
Ba = [Fr(1)] * 4
Bb = [Fr(1)] * 4
Sa = Sb = Fr(0)
hyp = (L_ * Ua + M_ * Ub == 1 and all(Ua * Ba[i] == Ba[i + 1] and Ub * Bb[i] == Bb[i + 1] for i in range(3))
       and Ub * Da == Ba[3] * Eps - Sa and Ua * Db == Bb[3] * Eps - Sb)
rhs = lambda c: (L_ ** 3 * Sa * Bb[0] + M_ ** 3 * Sb * Ba[0] + (L_ ** 3 * (Da * Bb[1]) + c * L_ ** 2 * M_ * (Ba[2] * Bb[1] * Eps)  # noqa: E731
                 + 3 * L_ * M_ ** 2 * (Ba[1] * Bb[2] * Eps) + M_ ** 3 * (Db * Ba[1])))
lhs = Ba[0] * Bb[0] * Eps
Wt("cube_identity", hyp and lhs == rhs(3), hyp and lhs != rhs(2), "ℚ, L = M = 1/2, the rest 1 or 0: %s against %s" % (lhs, rhs(2)))
Wt("coeff_Bin", A(1, 1) * mp.power(2, -1) == half, A(1, 1) * 2 != half, "a = 2, c = 1, n = 1")
Wt("mk_coeff'", True, 0 != 1, "f = 1: shifted coefficients all 0")
Wt("Dec.binP", not (1.5 <= 1 - 0.5), 1.5 <= 2 - 0.5 and grows(bn, 5), "a = R = 1, c = 1/2, σ = 3/2")
Wt("Dec.addP", True, grows([mp.mpf(n + 1) for n in NS], 5), "u = v = 1/(1 − X): uv has coefficients n + 1, class 0 fails")
for nm in ("Dec.CmulP", "Dec.mkP", "Dec.CpowP", "Dec.three1P", "Dec.three2P"):
    Wt(nm, True, grows([mp.mpf(n + 1) for n in NS], 5), "coefficients 1 or 3: class 1 fails")
Wt("Ser.binP", abs(sb - 2) < TOL, abs(sb - half) > 1, "a = c = R = 1, t = 1/2")
Wt("coeff_of_identity", 8 == 2 ** 3 * 1 * 1 + 0, 8 != 2 ** 2 * 1 * 1 + 0, "T = 8, x = 2, u = Bb = 1, y = 0, Rem = 0, m = 0")
Wt("bound_of_identity", True, grows([mp.mpf(m) for m in NS], 5), "T = Rem = 1/(1 − X), main = 0: 1 ≤ K/m fails")
d_true = planted(mp.mpf(1), I, half, 1, lambda t: 1, [mp.mpf(1)] + [mp.mpf(0)] * N, mut="")
fb = smul(bin_series(mp.mpf(1), half, N), bin_series(I, half, N))
kb_wrong = mp.power(1 - 1 / I, -half)
ka = mp.power(1 - 1 / I, -half)
d_wrong = [mp.mpf(0)] + [abs(fb[m] - (kb_wrong * choose(half + m - 1, m) * mp.power(I, -m) + ka * choose(half + m - 1, m)))
                         * mp.power(m, 1.5) for m in range(1, N + 1)]
hi_t, lo_t = windows(d_true)
hi_w, lo_w = windows(d_wrong)
Wt("darboux", hi_t < 2 * lo_t, hi_w > 2 * lo_w, "a = 1, b = i, α = 1/2, E = 1: ρ windows %s, %s; mutated %s, %s"
   % (mp.nstr(hi_t, 4), mp.nstr(lo_t, 4), mp.nstr(hi_w, 4), mp.nstr(lo_w, 4)))
# DarbouxH, at x = 1/2 (s = 0 unless named)
x = half
t0, t1, tm, tp = tau(x, 0), tau(x, -1), tau(x, -1), tau(x, 1)
Wt("exists_log_ball", abs(half - half) == 0, abs(half - half) == 0 and abs(mp.exp(mp.log(half) + I * mp.pi) + half) < TOL,
   "r = 1, f = t − 1/2: f(1/2) = 0 (the true hypothesis fails; e^L ≠ 0); e^c = f(0)")
Wt("eventuallyEq_of_exp", 2 * mp.pi * I != 0, abs(mp.exp(2 * mp.pi * I) - 1) < TOL, "f = 2πi, g = 0, z = 0")
Wt("one_sub_div_mem_slitPlane", not (1 < 1), 1 - 1 / 1 == 0, "t = a = 1")
Wt("eq_on_segment", True, half != 0, "f = t, g = 0, a = 1, u = 1/2: f(0) = g(0) but f ≠ g near 0")
Wt("tau_ne", t0 != t1, t0 == mp.conj(t1), "τ₀ = %s, τ₋₁ = %s" % (mp.nstr(t0, 6), mp.nstr(t1, 6)))
wq0 = wq(x, mp.mpf(0))
Wt("w_factor", abs(w(x, 0) - (0 - t0) * (0 - t1) * wq0) < TOL, abs(w(x, 0) - (0 - tp) * (0 - t1) * wq0) > half,
   "t = 0: w = 1, mutated %s" % mp.nstr((0 - tp) * (0 - t1) * wq0, 5))
wqt = [abs(wq(x, mp.mpf(10) ** -k) / mp.mpf(10) ** -k) for k in (2, 4, 6)]
Wt("differentiable_wq", abs(wq0 - 1 / (t0 * t1)) < TOL, abs(wq0) > 0.1 and grows(wqt, 50),
   "wq(0) = %s = 1/(τ₀τ₋₁); |wq(t)/t| at t = 10⁻², 10⁻⁴, 10⁻⁶: %s" % (mp.nstr(wq0, 5), [mp.nstr(v, 3) for v in wqt]))
Wt("ne_zero_of_factor", not (0 != 0), 0 != 1 and not (0 != 0), "f = h = 0, a = d = 0")
wq1 = wq(x, tp)
Wt("wq_ne_zero", tp == tau(x, 1), abs(wq1) < mp.mpf(10) ** -80 and abs(w(x, tp)) < mp.mpf(10) ** -80,
   "t = τ₁: the true hypothesis fails at ℓ = 1; |wq(τ₁)| = %s" % mp.nstr(abs(wq1), 3))
Wt("wq_ne_zero_ball", abs(tp) >= mp.pi, abs(tp) < 2 * mp.pi and abs(wq1) < mp.mpf(10) ** -80, "‖τ₁‖ = %s" % mp.nstr(abs(tp), 5))
Wt("q_ne_zero", abs(I * mp.pi) >= mp.pi, abs(q(I * mp.pi)) < TOL, "t = iπ: |q| = %s" % mp.nstr(abs(q(I * mp.pi)), 3))
ep = mp.mpf(10) ** -35
lim0 = Hg(x, 0, (1 - ep) * t0) * mp.power(ep, half)
Wt("const_of_ray", abs(lim0 - hcl(x, 0, 0)) < mp.mpf(10) ** -30, abs(lim0 - hcl(x, 0, 1)) > 0.01,
   "s = 0, ℓ = 0: G(τ₀) = lim = %s, h₀ = %s, h₁ = %s" % (mp.nstr(lim0, 6), mp.nstr(hcl(x, 0, 0), 6), mp.nstr(hcl(x, 0, 1), 6)))
Wt("re_alpha", mp.re((1 + 0) / mp.mpf(2)) == half, half != 1, "s = 0")
seg = [abs(mp.exp(u * tp)) * mp.power(abs(w(x, u * tp)), -half) * mp.sqrt(abs(1 - u * tp / t0) * abs(1 - u * tp / t1))
       for u in (1 - mp.mpf(10) ** -2, 1 - mp.mpf(10) ** -4, 1 - mp.mpf(10) ** -6)]
avoid = min(min(abs(w(x, u * tp)), abs(q(u * tp)) if u else 2) for u in [mp.mpf(k) / 1000 for k in range(990)])
Wt("exists_E", abs(t0) < mp.pi <= min(abs(tp), abs(tau(x, -2))), abs(tp) < 2 * mp.pi and grows(seg, 5) and avoid > 0.01,
   "|E| on [0, τ₁) at 1 − u = 10⁻², 10⁻⁴, 10⁻⁶: %s; min |w|, |q| on [0, 0.99τ₁] %s" % ([mp.nstr(v, 4) for v in seg], mp.nstr(avoid, 3)))
Wt("consts", abs(lim0 - hcl(x, 0, 0)) < mp.mpf(10) ** -30, abs(hcl(x, 0, 0) - hcl(x, 0, -1)) > 0.01
   and abs(hcl(x, 0, -1) - mp.conj(hcl(x, 0, 0))) < TOL, "h₀ = %s, h₋₁ = conj h₀" % mp.nstr(hcl(x, 0, 0), 6))
H0, r0, rho0 = RHO[("0.5", ("0", "0"))]
hi0, lo0 = windows(rho0)
rho0m = [v * m for m, v in enumerate(rho0)]
hi0m, lo0m = windows(rho0m)
Wt("step_iii", hi0 < 2 * lo0, hi0m > 2 * lo0m, "s = 0: ρ windows %s, %s; times m %s, %s"
   % (mp.nstr(hi0, 4), mp.nstr(lo0, 4), mp.nstr(hi0m, 4), mp.nstr(lo0m, 4)))
Wt("choose_eq_Gamma", choose(1, 1) == mp.gamma(2) / (mp.gamma(1) * 1), choose(1, 1) != mp.gamma(3) / (mp.gamma(1) * 1), "c = m = 1")
Z0 = t0 - half * (mp.log(2 * (1 - x ** 2)) + mp.log(-t0))
Z1 = t0 - half * (2 * mp.log(x) + mp.log(t0)) - half * (mp.log(2 * (1 - x ** 2)) + mp.log(-t0))
ss_ = -Z0 / Z1
Wt("hcl_ne_zero", hcl(x, ss_, 0) != 0, abs(hcl(x, ss_, 0) - 1) < TOL, "s = %s: hcl = %s" % (mp.nstr(ss_, 5), mp.nstr(hcl(x, ss_, 0), 5)))
al3 = (1 + mp.mpf(-3)) / 2
Wt("term_ne_zero", not (-1 < -3), mp.rf(al3, 2) == 0, "s = −3, m = 2: α = %s, α(α + 1) = %s (Lean: Γ(1)/Γ(−1) = 1/0 = 0)" % (al3, mp.rf(al3, 2)))
tm1 = abs(hcl(x, 0, 0) * mp.gamma(half + 1) / (mp.gamma(half) * mp.factorial(1)) * mp.power(t0, -1))  # ‖term x 0 0 1‖
lhs_t = abs(hcl(x, 0, 0)) * (half * mp.power(1, half - 1))
Wt("norm_term_ge", half * mp.power(1, half - 1) <= abs(A(half, 1)) and lhs_t * abs(t0) ** -1 <= tm1 * (1 + TOL),
   lhs_t * abs(t0) ** 0 > tm1 * (1 + mp.mpf("0.1")), "m = 1, k = 1/2: ‖term‖ %s, mutated left side %s; ‖τ₀‖ = %s"
   % (mp.nstr(tm1, 5), mp.nstr(lhs_t, 5), mp.nstr(abs(t0), 5)))
k_, hn_, r_, K_, E_, a_, m_, T_ = 1, 1, 1, 1, Fr(1), 2, 2, Fr(2)
hyp = 1 <= m_ and 0 < k_ and 0 < hn_ and 0 < r_ and abs(E_) <= K_ * Fr(m_) ** (a_ - 2) * r_ \
    and hn_ * (k_ * Fr(m_) ** (a_ - 1)) * r_ <= abs(T_)
lhs = abs(E_ / (2 * T_))
Wt("delta_bound", hyp and lhs <= Fr(K_, 2 * k_ * hn_) / m_, hyp and not (lhs <= Fr(K_, 2 * k_ * hn_) / m_ ** 2),
   "k = hn = r = K = E = 1, a = 2, m = 2, T = 2: %s against %s" % (lhs, Fr(K_, 2 * k_ * hn_) / m_ ** 2))
Wt("hc_alpha", not (1 < 1), (1 + 1) / 2 - 1 + 0 == 0, "s = 1, m = 0")
T0 = [hcl(x, 0, 0) * A(half, m) * mp.power(t0, -m) for m in range(N + 1)]
T1 = [hcl(x, 0, -1) * A(half, m) * mp.power(t1, -m) for m in range(N + 1)]
LB = [mp.mpf(0)] + [(abs(T0[m]) * abs(1 - 1 / t0) - abs(r0[m])) / (abs(T0[m]) / abs(t0) + abs(T1[m])) for m in range(1, N + 1)]
mlb_hi = min(m * LB[m] for m in range(150, 201))
mlb_lo = max(m * LB[m] for m in range(25, 51))
Wt("step_iii_paper", hi0 < 2 * lo0, mlb_hi > 2 * mlb_lo and LB[N] > 0.1,
   "s = 0: max|δ| ≥ %s at m = 200; m·bound min on [150, 200] %s, max on [25, 50] %s"
   % (mp.nstr(LB[N], 4), mp.nstr(mlb_hi, 4), mp.nstr(mlb_lo, 4)))
hs3 = [abs(Hg(x, 0, (1 - mp.mpf(10) ** -k) * t0)) for k in (2, 4, 6)]
Wt("exists_series", q(0) == 2 and w(x, 0) == 1, grows(hs3, 5), "|Hg((1 − ε)τ₀)| at ε = 10⁻², 10⁻⁴, 10⁻⁶: %s"
   % [mp.nstr(v, 4) for v in hs3])
Wt("uniq", not (1 != 1), 1 != -1 and 1 + (-1) == 0, "u = v = 1, d₀ = 1, d₁ = −1")
Wt("no_bound", not (1 != 1), 1 != -1 and abs(1 * (1 - 1)) <= 0, "a = b = 1, d₀ = 1, d₁ = −1, g = 1, C = 0")
Wt("control_of", not (0 != 0 or 0 != 0), (0 != 0 or 0 != 1) and hi0 < 2 * lo0, "d₀ = d₁ = 0: step_iii's bound holds (part 3)")
al_, m_ = mp.mpf(1), 1
d_ = choose(al_ + m_ - 1, m_) - choose(al_ + m_, m_)
Wt("choose_shift", abs(d_ + m_ / al_ * choose(al_ + m_ - 1, m_)) < TOL, abs(d_ - m_ / al_ * choose(al_ + m_ - 1, m_)) > half,
   "α = m = 1: %s against %s" % (mp.nstr(d_, 3), mp.nstr(m_ / al_ * choose(al_ + m_ - 1, m_), 3)))
Wt("exp_two_pi_ne_one", not (1 < 1), abs(mp.exp(2 * mp.pi * I) - 1) < TOL, "α = 1")

names = []
for suf in ("zp", "zq"):
    stack = []
    for l in REVIEW[suf].split("\n"):
        m = re.match(r"namespace (Dec|Ser)$", l)
        if m:
            stack.append(m.group(1))
        elif re.match(r"end (Dec|Ser)$", l):
            stack.pop()
        m = re.match(r"theorem wrong_(\S+)", l)
        if m:
            names.append(".".join(stack + [m.group(1)]))
same = sorted(names) == sorted(W)
rep(5, "tested names = the files' breaks", same, "%d breaks, %d witnesses; missing %s, extra %s"
    % (len(names), len(W), sorted(set(names) - set(W)), sorted(set(W) - set(names))))
parts = sorted({p for p, _ in fails})
print("%s (%d failures; parts %s); mutate=%s" % ("FAIL" if fails else "PASS", len(fails), parts, MUT or "none"))
sys.exit(1 if fails else 0)
