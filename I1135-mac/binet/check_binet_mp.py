#!/usr/bin/env python3
"""Proposition 4 step (iv) in mpmath (#1135, the independent check of DSS/Proposition4Binet.lean).

Q(eps) = G(kappa)/(G(beta)G(kappa - beta)) (2 eps)^beta (1 + eps)^(-beta) G(beta), kappa = (1 + 1/eps)/2, every power
principal, as `Proposition4Rate.Q` defines it. Its series is built here from DLMF 5.11.8 (the Bernoulli-polynomial
series of ln G(z + h)), with no Laplace integral and no density F:
    ln G(kappa) - ln G(kappa - beta) - beta ln kappa ~ sum_{k>=2} (-1)^k (B_k(0) - B_k(-beta)) / (k(k - 1) kappa^(k-1)),
composed with 1/kappa = 2 eps/(1 + eps) and exponentiated as power series. mpmath supplies its arithmetic, gamma,
bernpoly, quad and diff. Parts, each exit 0 iff all hold:

  --part=series  at five complex beta: p_0 = 1 and p_1 = -beta(beta + 1); for N = 1..8, r_N(eps) = (Q(eps) -
                 sum_{j<N} p_j eps^j)/eps^N tends to p_N at rate eps: |r_N - p_N| at eps = 1e-4 over that at 2e-4 within
                 [0.4, 0.6], and |r_N - p_N| below 1e-2 (|p_N| + |p_{N+1}| + 1) at eps = 1e-4. --mut=eps reads eps in
                 place of 1/kappa, --mut=bpos B_k(beta) in place of B_k(-beta): each must fail.
  --part=growth  the p_j to j = 60 at 50 digits agree with a 100-digit run to 1e-30 (relative). The singularities of
                 log Q's Borel transform nearest 0 are simple poles at +-i pi, so |p_j| ~ C (j - 1)!/pi^j: the
                 estimate pi ((|p_60|/59!)/(|p_45|/44!))^(1/15), free of C, lies in [0.97, 1.03]; and |p_j| r^j/j!
                 falls for r = 0.9 pi and grows for r = 1.1 pi between j = 40 and 60 (Borel radius pi). The j-th root
                 of |p_j|/j! is printed only: C^(1/j) moves it by up to 15% at j = 60 (C = 5.5e4 at beta = -1.2 + 2i).
                 --mut=eps must fail.
  --part=rep     Binet's representation: exp(-I(kappa)) with I(kappa) = int_0^inf e^(-kappa t) F(t) dt by quadrature
                 equals G(kappa)/(G(kappa - beta) kappa^beta) at three beta and two kappa, to 1e-30. Shares F's formula
                 with the Lean definition. --mut=sign drops the term beta(1 - e^(-t)) of F's numerator: must fail.
  --part=points  the values that the review files' docstrings name (MustFail1135bi, bj, bk, marked with this part)
                 and the controls' points, and that each mutated statement is false there. --mutate=true asks each
                 to be true: must fail on every one.
"""
import sys

import mpmath as mp
from mpmath import gamma as G
from mpmath import mpc, mpf


def opt(name, default):
    return type(default)(next((a.split("=", 1)[1] for a in sys.argv if a.startswith(f"--{name}=")), default))


BETAS = [mpc(0, 1), mpc("0.3", "0.7"), mpc("-1.2", "2"), mpc("2.5", "-0.4"), mpc("0.05", "-1.5")]


def Q(beta, eps):
    kap = (1 + 1 / eps) / 2
    return G(kap) / (G(beta) * G(kap - beta)) * (2 * eps) ** beta * (1 + eps) ** (-beta) * G(beta)


def smul(a, b, J):
    return [mp.fsum(a[i] * b[j - i] for i in range(j + 1)) for j in range(J)]


def sexp(a, J):
    """exp of a power series with a[0] = 0, by n e_n = sum_{k=1}^n k a_k e_{n-k}"""
    assert a[0] == 0
    e = [mpc(1)] + [mpc(0)] * (J - 1)
    for n in range(1, J):
        e[n] = mp.fsum(k * a[k] * e[n - k] for k in range(1, n + 1)) / n
    return e


def pcoef(beta, J, mut=""):
    """p_0..p_{J-1}: DLMF 5.11.8 in 1/kappa, composed with 1/kappa = 2 eps/(1 + eps), then exp"""
    hb = beta if mut == "bpos" else -beta
    c = [mpc(0)] * J  # c[m]: coefficient of kappa^(-m) in ln g
    for k in range(2, J + 1):
        if k - 1 < J:
            c[k - 1] = (-1) ** k * (mp.bernpoly(k, 0) - mp.bernpoly(k, hb)) / (k * (k - 1))
    u = [mpc(0)] * J  # 1/kappa as a series in eps
    for j in range(1, J):
        u[j] = (2 * eps1(j)) if mut != "eps" else (mpc(1) if j == 1 else mpc(0))
    L = [mpc(0)] * J
    um = [mpc(1)] + [mpc(0)] * (J - 1)
    for m in range(1, J):
        um = smul(um, u, J)
        for j in range(J):
            L[j] += c[m] * um[j]
    return sexp(L, J)


def eps1(j):
    """coefficient of eps^j in eps/(1 + eps)"""
    return mpf(-1) ** (j - 1)


def part_series(mut):
    fails = []
    worst = 0
    for beta in BETAS:
        p = pcoef(beta, 12, mut)
        if abs(p[0] - 1) > mpf(10) ** -40 or abs(p[1] + beta * (beta + 1)) > mpf(10) ** -40:
            fails.append(f"beta={mp.nstr(beta, 4)}: p0 = {mp.nstr(p[0], 8)}, p1 = {mp.nstr(p[1], 8)}")
        for N in range(1, 9):
            d = []
            for eps in (mpf("2e-4"), mpf("1e-4")):
                S = mp.fsum(p[j] * eps ** j for j in range(N))
                d.append(abs((Q(beta, eps) - S) / eps ** N - p[N]))
            ratio = d[1] / d[0]
            bound = mpf("1e-2") * (abs(p[N]) + abs(p[N + 1]) + 1)
            worst = max(worst, d[1] / bound)
            if not (mpf("0.4") <= ratio <= mpf("0.6") and d[1] < bound):
                fails.append(f"beta={mp.nstr(beta, 4)} N={N}: |r_N - p_N| = {mp.nstr(d[1], 5)}, ratio "
                             f"{mp.nstr(ratio, 5)}")
        print(f"beta={mp.nstr(beta, 4)}: p_1..p_4 = " + ", ".join(mp.nstr(x, 8) for x in p[1:5]))
    print(f"largest |r_N - p_N| over its bound at eps = 1e-4: {mp.nstr(worst, 5)}")
    return fails


def part_growth(mut):
    fails = []
    J = 61
    for beta in BETAS:
        p = pcoef(beta, J, mut)
        with mp.workdps(100):
            p2 = pcoef(beta, J, mut)
        rel = max(abs(p[j] - p2[j]) / abs(p2[j]) for j in range(1, J) if p2[j] != 0)
        root = max((abs(p[j]) / mp.factorial(j)) ** (mpf(1) / j) * mp.pi for j in range(50, J))
        two = mp.pi * ((abs(p[60]) / mp.factorial(59)) / (abs(p[45]) / mp.factorial(44))) ** (mpf(1) / 15)
        w = lambda r, j: abs(p[j]) * r ** j / mp.factorial(j)  # noqa: E731
        lo = max(w(mpf("0.9") * mp.pi, j) for j in range(55, J)) < max(w(mpf("0.9") * mp.pi, j) for j in range(40, 46))
        hi = min(w(mpf("1.1") * mp.pi, j) for j in range(55, J)) > max(w(mpf("1.1") * mp.pi, j) for j in range(40, 46))
        print(f"beta={mp.nstr(beta, 4)}: 50 vs 100 digits {mp.nstr(rel, 3)}; two-point radius/pi {mp.nstr(two, 6)}; "
              f"falls at 0.9 pi {lo}; grows at 1.1 pi {hi}; max_j pi (|p_j|/j!)^(1/j), j in [50, 60]: "
              f"{mp.nstr(root, 6)}; C = |p_60| pi^60/59! = {mp.nstr(abs(p[60]) * mp.pi ** 60 / mp.factorial(59), 4)}")
        if not (rel < mpf(10) ** -30 and mpf("0.97") <= two <= mpf("1.03") and lo and hi):
            fails.append(f"beta={mp.nstr(beta, 4)}")
    return fails


def Fd(beta, t, mut=""):
    num = mp.expm1(beta * t) - (0 if mut == "sign" else beta * (-mp.expm1(-t)))
    return num / (t * (-mp.expm1(-t)))


def Ib(beta, kap, mut=""):
    return mp.quad(lambda t: mp.exp(-kap * t) * Fd(beta, t, mut), [0, 1, 10, mp.inf])


def g(beta, kap):
    return G(kap) / (G(kap - beta) * mpf(kap) ** beta)


def part_rep(mut):
    fails = []
    for beta in BETAS[:3]:
        for kap in (mpf(4) + abs(beta), mpf("7.5") + abs(beta)):
            d = abs(mp.exp(-Ib(beta, kap, mut)) - g(beta, kap)) / abs(g(beta, kap))
            print(f"beta={mp.nstr(beta, 4)} kappa={mp.nstr(kap, 6)}: relative difference {mp.nstr(d, 3)}")
            if not d < mpf(10) ** -30:
                fails.append(f"beta={mp.nstr(beta, 4)} kappa={mp.nstr(kap, 6)}")
    return fails


def part_points(mutate):
    """each (claim, value, ok): ok is what makes the mutated statement false"""
    one, i = mpf(1), mpc(0, 1)
    Nn = lambda b, t: mp.expm1(b * t) - b * (-mp.expm1(-t))  # noqa: E731
    E = lambda t: -mp.expm1(-t) / t  # noqa: E731
    H = lambda b, t: mp.exp(-t / 2) * (Fd(b, t) if t != 0 else (b ** 2 + b) / 2)  # noqa: E731
    F01 = Fd(one, mpf("0.01"))
    I100, I55, I105 = Ib(one, 100), Ib(one, mpf("5.5")), Ib(one, mpf("10.5"))
    lhs_sub = Ib(2, 5) - Ib(2, 6)
    rhs_sub = -mp.log(1 - mpf(2) / 5) + 2 * -mp.log(1 + one / 5)
    mut_sub = -mp.log(1 - mpf(2) / 5) + -mp.log(1 + one / 5)
    g4 = g(i, 4)
    p = pcoef(i, 3)
    z0 = 2 * mp.pi * i
    M0 = Nn(i, z0) / z0 ** 2
    st = mp.exp(-(Ib(one, 4) - Ib(one, 5)))
    rows = [
        ("M_of_ne: N(2) = e^2 - 2 + e^-2 at beta = 1, not 0", Nn(one, 2), abs(Nn(one, 2)) > 5),
        ("F_ofReal: F(1) at beta = 1, against the changed N(1)/(1 - e)", Nn(one, 1) / (-mp.expm1(-1)) -
         Nn(one, 1) / (1 - mp.e), abs(Nn(one, 1)) > 1),
        ("norm_F_le, norm_exp_mul_F_le: F(1/100) > 1 at beta = 1, bound e^0.03/2", F01,
         F01 > 1 and mp.exp(mpf("0.03")) / 2 < 1),
        ("norm_I_le: I(100) = 0.01005 at beta = 1, against 2e-4", I100,
         abs(I100 - mpf("0.01005")) < 1e-5 and I100 > 2 / mpf(100) ** 2),
        ("I_sub: at beta = 2, kappa = 5 the true right side matches, the changed one is off by log(6/5)",
         lhs_sub - mut_sub, abs(lhs_sub - rhs_sub) < 1e-30 and abs(abs(lhs_sub - mut_sub) - mp.log(mpf(6) / 5)) < 1e-30),
        ("g_eq: g(4)^2 at beta = i, not 1", g4 ** 2, abs(g4 ** 2 - 1) > mpf("0.01")),
        ("hasFPowerSeriesAt_H: H(0) = 3, H(1) = 4.92 at beta = 2", H(2, 1),
         H(2, 0) == 3 and abs(H(2, 1) - mpf("4.92")) < 0.005),
        ("I_kap: I(5.5) = 0.2007 and I(10.5) = 0.1001 at beta = 1", I55 - I105,
         abs(I55 - mpf("0.2007")) < 5e-5 and abs(I105 - mpf("0.1001")) < 5e-5),
        ("control_b1, bcoef_one, bcoef_bound: b_1 = 1 - i at beta = i, not (1 - i)/2", p[1],
         abs(p[1] - (1 - i)) < 1e-40),
        ("control_frullani_sign: the integral at c = 1, kappa = 2 is log 2 = -log(1/2), not log(1/2)",
         mp.quad(lambda t: mp.exp(-2 * t) * mp.expm1(t) / t, [0, mp.inf]),
         abs(mp.quad(lambda t: mp.exp(-2 * t) * mp.expm1(t) / t, [0, mp.inf]) - mp.log(2)) < 1e-30),
        ("control_step_term, step_factor: exp(-(I(4) - I(5))) = 15/16 at beta = 1, not 3/4", st,
         abs(st - mpf(15) / 16) < 1e-30),
        ("control_F_analytic, differentiableAt_F: E(2 pi i) = 0 and M(2 pi i) != 0 at beta = i", M0,
         abs(E(z0)) < 1e-40 and abs(M0 - (mp.exp(-2 * mp.pi) - 1) / z0 ** 2) < 1e-40 and abs(M0) > 0.02),
    ]
    fails = []
    for name, v, ok in rows:
        if mutate == "true":
            ok = not ok
        print(f"{'ok  ' if ok else 'FAIL'} {name}: {mp.nstr(v, 10)}")
        if not ok:
            fails.append(name)
    return fails


def main():
    mp.mp.dps = opt("dps", 50)
    part, mut = opt("part", ""), opt("mut", "")
    if part == "series":
        fails = part_series(mut)
    elif part == "growth":
        fails = part_growth(mut)
    elif part == "rep":
        fails = part_rep(mut)
    elif part == "points":
        fails = part_points(opt("mutate", ""))
    else:
        raise SystemExit("--part=series|growth|rep|points")
    for x in fails[:40]:
        print("FAIL", x)
    print(f"{len(fails)} failures" if fails else f"PASS ({part})")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
