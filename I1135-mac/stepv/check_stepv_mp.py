#!/usr/bin/env python3
"""Proposition 4 step (v) and eq:prop4 in mpmath (#1135, the independent check of DSS/Proposition4Product.lean).

y(eps) = x 2F1(alpha, beta; kappa; x^2), alpha = (1 + s)/2, beta = (2 + s)/2, kappa = (1 + 1/eps)/2, as `yfun` defines
it. Since 1/(kappa)_n = (2 eps)^n / prod_{i<n} (1 + (2i + 1) eps), the n-th term of the hypergeometric sum is O(eps^n),
so the eps^k coefficient of y is a finite sum over n <= k (row 8's loss_yk.py uses the same rearrangement):
    y_k = x sum_{n<=k} (alpha)_n (beta)_n (2 x^2)^n / n! [eps^(k-n)] prod_{i<n} (1 + (2i + 1) eps)^(-1).
The Lean side's coefficients are y_k = K0 (c * a)_k with K0 = x 2^(-s/2)/G(beta), a_m = H_m G(m + beta), H_m the Taylor
coefficients of H(t) = exp((1 + s) t + (s/2) Log q(t) - alpha Log w(x, t)) at 0 (q(t) = (1 - e^(-2t))/t,
w = 1 - x^2 + x^2 e^(-2t)), and c the coefficients of Q(eps)(1 + eps)^beta. Here H's series comes from power-series
log and exp of q's and w's series, and c from DLMF 5.11.8 (the Bernoulli-polynomial series of ln G(kappa) -
ln G(kappa - beta) - beta ln kappa in 1/kappa = 2 eps/(1 + eps), exponentiated) times the binomial series of
(1 + eps)^beta, with no Laplace integral, no Watson's lemma and no Darboux step. M_k is eq:prop4's closed form, `Mk`,
with principal powers. mpmath supplies the arithmetic, gamma, bernpoly and hyp2f1. The points are x = 0.5, 0.8, 0.9 and
s = 0.5i, -0.3 - 0.8i (|Phi(x)| < (sqrt 3/2) pi, -1 < Re s < 1, Im s != 0 at each). Parts, each exit 0 iff all hold;
the criteria were fixed before the first run on real data:

  --part=coef    (a) |y_k - K0 (c * a)_k| / |y_k| < 1e-30 for every k <= 150, at --dps (default 400), and each side
                 agrees with its own run at dps + 100 to 1e-30 (relative), so the digits the rearrangement loses are
                 counted. --mut=k2 (K0 without 2^(1 - beta) = 2^(-s/2)), --mut=d (c = b, the factor (1 + eps)^beta
                 left out) and --mut=alpha (a_m = H_m G(m + alpha)) must fail.
  --part=fn      (a, on the function) r_N(eps) = (y(eps) - sum_{k<N} y_k eps^k)/eps^N, with y(eps) from mpmath's
                 hyp2f1 and y_k = K0 (c * a)_k, tends to y_N at rate eps for N = 1..8: |r_N - y_N| at eps = 1e-4
                 over that at 2e-4 within [0.4, 0.6], and |r_N - y_N| < 1e-2 (|y_N| + |y_{N+1}| + 1) at 1e-4, at 80
                 digits. --mut=eps multiplies the sum by eps^beta (eps^beta left uncancelled, which no coefficient
                 sequence can express) and --mut=k2 drops 2^(-s/2): each must fail.
  --part=growth  (b) B(k) = k |y_k/(K0 a_k) - 1|, y_k from the hypergeometric sum, stays bounded: the least-squares
                 slope of log max_{k in window} B(k) against log of the window's middle k, over the ten windows
                 [51, 60], ..., [141, 150], is at most 0.5 (bounded gives 0, a term of order 1 gives 1), at 400
                 digits. --mut=alpha and --mut=k2 must fail.
  --part=closed  (c) C(k) = k |y_k/M_k - 1| stays bounded, by the same slope criterion. --mut=drop (M_k without its
                 l = -1 term, `control_drop_neg_one`) and --mut=k2 must fail.
  --part=points  the values that the review files' docstrings name (MustFail1135pb, pc, marked with this part) and the
                 points of the controls, each making its mutated statement false there. --mutate=true asks each to be
                 true: must fail on every one.

--out=FILE (growth, closed) writes k and B(k) or C(k) per point as CSV, for the graph.
"""
import sys

import mpmath as mp
from mpmath import gamma as G
from mpmath import mpc, mpf


def opt(name, default):
    return type(default)(next((a.split("=", 1)[1] for a in sys.argv if a.startswith(f"--{name}=")), default))


XS = ["0.5", "0.8", "0.9"]
SS = [mpc(0, "0.5"), mpc("-0.3", "-0.8")]
K = 151


def points():
    return [(mpf(x), s) for x in XS for s in SS]


def smul(a, b, J):
    return [mp.fsum(a[i] * b[j - i] for i in range(j + 1)) for j in range(J)]


def sexp(a, J):
    """exp of a power series with a[0] = 0, by n e_n = sum_{k=1}^n k a_k e_{n-k}"""
    assert a[0] == 0
    e = [mpc(1)] + [mpc(0)] * (J - 1)
    for n in range(1, J):
        e[n] = mp.fsum(k * a[k] * e[n - k] for k in range(1, n + 1)) / n
    return e


def slog(a, J):
    """log of a power series with a[0] = 1, from a L' = a': L_n = a_n - (1/n) sum_{k=1}^{n-1} k L_k a_{n-k}"""
    assert a[0] == 1
    L = [mpc(0)] * J
    for n in range(1, J):
        L[n] = a[n] - mp.fsum(k * L[k] * a[n - k] for k in range(1, n)) / n
    return L


def bcoef(beta, J):
    """Q's series: DLMF 5.11.8 in 1/kappa, [eps^j] (1/kappa)^m = 2^m (-1)^(j - m) C(j - 1, m - 1), then exp"""
    cl = [mpc(0)] * J
    for m in range(1, J):
        k = m + 1
        cl[m] = (-1) ** k * (mp.bernpoly(k, 0) - mp.bernpoly(k, -beta)) / (k * (k - 1))
    L = [mpc(0)] * J
    for j in range(1, J):
        L[j] = mp.fsum(cl[m] * 2 ** m * (-1) ** (j - m) * mp.binomial(j - 1, m - 1) for m in range(1, j + 1))
    return sexp(L, J)


def ccoef(beta, J, mut=""):
    b = bcoef(beta, J)
    if mut == "d":
        return b
    d = [mpc(1)] + [mpc(0)] * (J - 1)
    for j in range(1, J):
        d[j] = d[j - 1] * (beta - (j - 1)) / j
    return smul(b, d, J)


def hcoef(x, s, J):
    """Taylor coefficients of H at 0, from the series of q/2 and w (q(0) = 2, w(0) = 1)"""
    q2 = [mpf(-2) ** n / mp.factorial(n + 1) for n in range(J)]
    w = [mpf(1)] + [x ** 2 * mpf(-2) ** n / mp.factorial(n) for n in range(1, J)]
    Lq, Lw = slog(q2, J), slog(w, J)
    E = [s / 2 * Lq[n] - (1 + s) / 2 * Lw[n] for n in range(J)]
    E[1] += 1 + s
    return [mpf(2) ** (s / 2) * h for h in sexp(E, J)]


def K0(x, s, mut=""):
    return x / G((2 + s) / 2) if mut == "k2" else x * mpf(2) ** (-s / 2) / G((2 + s) / 2)


def acoef(x, s, J, mut=""):
    sh = (1 + s) / 2 if mut == "alpha" else (2 + s) / 2
    return [h * G(m + sh) for m, h in enumerate(hcoef(x, s, J))]


def ylean(x, s, J, mut=""):
    """K0 (c * a)_k, Lean's ycoef"""
    return [K0(x, s, mut) * v for v in smul(ccoef((2 + s) / 2, J, mut), acoef(x, s, J, mut), J)]


def yhyp(x, s, J):
    """the eps-coefficients of x 2F1(alpha, beta; kappa; x^2) by the finite sums over n <= k"""
    al, be = (1 + s) / 2, (2 + s) / 2
    y = [mpc(0)] * J
    e = [mpf(1)] + [mpf(0)] * (J - 1)
    t = mpc(x)
    for n in range(J):
        for m in range(J - n):
            y[n + m] += t * e[m]
        t *= (al + n) * (be + n) * 2 * x ** 2 / (n + 1)
        for m in range(1, J):
            e[m] -= (2 * n + 1) * e[m - 1]
    return y


def Phi(x):
    return mp.log(x) - mp.log(1 - x ** 2) / 2


def tau(x, l):
    return Phi(x) - mpc(0, 1) * mp.pi * (l + mpf(1) / 2)


def Kc(s, l):
    return mp.exp(-(2 * l + 1) * mp.pi * mpc(0, 1) * (1 + s)) * mpf(2) ** (-s - mpf(1) / 2)


def Tl(x, s, l, k):
    Lc = x ** 2 * (1 - x ** 2) ** (-1 - s) / (G((1 + s) / 2) * G((2 + s) / 2))
    return Kc(s, l) * tau(x, l) ** (-(k + s + mpf(1) / 2)) * (Lc * G(s + mpf(1) / 2 + k))


def Mk(x, s, k, mut=""):
    return Tl(x, s, 0, k) + (0 if mut == "drop" else Tl(x, s, -1, k))


def ratio(s, k):
    al, be = (1 + s) / 2, (2 + s) / 2
    return G(al + k) * G(be + k) / (G(1 + k) * G(s + mpf(1) / 2 + k))


def W(x, s):
    return mp.exp(-2 * s.imag * (mp.pi - mp.arg(tau(x, -1))))


def name(x, s):
    return f"x={mp.nstr(x, 3)} s={mp.nstr(s, 3)}"


def part_coef(mut):
    fails = []
    D = mp.mp.dps
    for x, s in points():
        yh, yl = yhyp(x, s, K), ylean(x, s, K, mut)
        with mp.workdps(D + 100):
            yh2, yl2 = yhyp(x, s, K), ylean(x, s, K, mut)
        rel = max(abs(yh[k] - yl[k]) / abs(yh[k]) for k in range(K))
        ph = max(abs(yh[k] - yh2[k]) / abs(yh2[k]) for k in range(K))
        pl = max(abs(yl[k] - yl2[k]) / abs(yl2[k]) for k in range(K))
        print(f"{name(x, s)}: max_k<=150 |y_k - K0 (c*a)_k|/|y_k| {mp.nstr(rel, 3)}; dps {D} against {D + 100}: "
              f"hypergeometric {mp.nstr(ph, 3)}, K0 (c*a) {mp.nstr(pl, 3)}; |y_150| {mp.nstr(abs(yh[K - 1]), 4)}; "
              f"y_0..y_2 = " + ", ".join(mp.nstr(v, 8) for v in yh[:3]))
        if not (rel < mpf(10) ** -30 and ph < mpf(10) ** -30 and pl < mpf(10) ** -30):
            fails.append(name(x, s))
    return fails


def part_fn(mut):
    fails = []
    worst = 0
    for x, s in points():
        al, be = (1 + s) / 2, (2 + s) / 2
        yk = ylean(x, s, 12, "" if mut == "eps" else mut)
        for N in range(1, 9):
            d = []
            for eps in (mpf("2e-4"), mpf("1e-4")):
                kap = (1 + 1 / eps) / 2
                S = mp.fsum(yk[k] * eps ** k for k in range(N)) * (eps ** be if mut == "eps" else 1)
                d.append(abs((x * mp.hyp2f1(al, be, kap, x ** 2) - S) / eps ** N - yk[N]))
            r = d[1] / d[0]
            bound = mpf("1e-2") * (abs(yk[N]) + abs(yk[N + 1]) + 1)
            worst = max(worst, d[1] / bound)
            if not (mpf("0.4") <= r <= mpf("0.6") and d[1] < bound):
                fails.append(f"{name(x, s)} N={N}: |r_N - y_N| = {mp.nstr(d[1], 5)}, ratio {mp.nstr(r, 5)}")
        print(f"{name(x, s)}: y_1..y_4 = " + ", ".join(mp.nstr(v, 8) for v in yk[1:5]))
    print(f"largest |r_N - y_N| over its bound at eps = 1e-4: {mp.nstr(worst, 5)}")
    return fails


def slope(v):
    """least-squares slope of log max over the windows [51, 60], ..., [141, 150] against log of their middles"""
    xs, ys = [], []
    for w0 in range(51, 142, 10):
        xs.append(mp.log(w0 + mpf("4.5")))
        ys.append(mp.log(max(v[k] for k in range(w0, w0 + 10))))
    mx, my = mp.fsum(xs) / len(xs), mp.fsum(ys) / len(ys)
    return mp.fsum((a - mx) * (b - my) for a, b in zip(xs, ys)) / mp.fsum((a - mx) ** 2 for a in xs)


def part_bounded(which, mut):
    fails, rows = [], []
    for x, s in points():
        yh = yhyp(x, s, K)
        if which == "growth":
            k0, a = K0(x, s, mut), acoef(x, s, K, mut)
            v = [k * abs(yh[k] / (k0 * a[k]) - 1) for k in range(K)]
        else:
            M = [Mk(x, s, k, mut) for k in range(K)]
            if mut == "k2":
                M = [m * mpf(2) ** (s / 2) for m in M]
            v = [k * abs(yh[k] / M[k] - 1) for k in range(K)]
        sl = slope(v)
        rows.append((x, s, v))
        print(f"{name(x, s)}: slope {mp.nstr(sl, 4)}; max over [1, 150] {mp.nstr(max(v[1:]), 5)}, over [51, 150] "
              f"{mp.nstr(max(v[51:]), 5)}; at 50, 100, 150: " + ", ".join(mp.nstr(v[k], 5) for k in (50, 100, 150)))
        if not sl <= mpf("0.5"):
            fails.append(f"{name(x, s)}: slope {mp.nstr(sl, 4)}")
    out = opt("out", "")
    if out:
        with open(out, "w") as f:
            f.write("x,s,k,value\n")
            for x, s, v in rows:
                for k in range(1, K):
                    f.write(f"{mp.nstr(x, 3)},{mp.nstr(s, 3)},{k},{mp.nstr(v[k], 10)}\n")
    return fails


def part_points(mutate):
    """each (claim, value, ok): ok is what makes the mutated statement false"""
    x, s = mpf(1) / 2, mpc(0, 1)
    al, be = (1 + s) / 2, (2 + s) / 2
    y0 = ylean(x, s, 3)[0]
    yeps = x * mp.hyp2f1(al, be, (1 + mpf(10) ** 6) / 2, x ** 2)
    q = ratio(s, 1) / ratio(s, 0)
    T0, T1 = Tl(x, s, 0, 0), Tl(x, s, -1, 0)
    Wh = W(x, s)
    c1 = ccoef(mpc(0, 1), 3)[1]
    sq = mp.sqrt(3) / 2 * mp.pi
    ph = [Phi(mpf(v)) for v in XS]
    Ws = [W(px, ps) for px, ps in points()]
    two = mpf(2) ** (mpc(0, 1) / 2)
    R1000 = G(s + 1001) / (mp.factorial(1000) * mpf(1000) ** s)
    rows = [
        ("y_asymp, y_unique: y_0 = K0 c_0 a_0 = x = 1/2 and y(1e-6) -> 1/2, so 2 y_0 != y_0", y0,
         abs(y0 - x) < mpf(10) ** -40 and abs(yeps - x) < mpf(10) ** -4 and abs(2 * y0 - y0) > mpf("0.1")),
        ("T_identity: ratio(s, 1)/ratio(s, 0) = (7 + i)/10 at s = i, not 1, and T_0(0) != 0", q,
         abs(q - mpc("0.7", "0.1")) < mpf(10) ** -40 and abs(q - 1) > mpf("0.1") and abs(T0) > mpf("0.01")),
        ("norm_T_neg_one: W = 0.0847 at x = 1/2, s = i, |T_-1(0)|/|T_0(0)| = W, and W != 1/W", Wh,
         abs(Wh - mpf("0.0847")) < mpf("5e-5") and abs(abs(T1) / abs(T0) - Wh) < mpf(10) ** -40 and
         abs(Wh - 1 / Wh) > 1),
        ("norm_T_zero: |tau_0| = 1.664 at x = 1/2, not 1", abs(tau(x, 0)),
         abs(abs(tau(x, 0)) - mpf("1.664")) < mpf("5e-4") and abs(abs(tau(x, 0)) - 1) > mpf("0.1")),
        ("Mk_eq: T_-1(0) != 0 at x = 1/2, s = i", abs(T1), abs(T1) > mpf("0.001")),
        ("K0_acoef: ratio(s, 0) T_0(0) != 0 at x = 1/2, s = i", abs(ratio(s, 0) * T0),
         abs(ratio(s, 0) * T0) > mpf("0.001")),
        ("ycoef_eq: K0 G(beta) = x 2^(-s/2) != 0 at x = 1/2, s = i", abs(K0(x, s) * G(be)),
         abs(K0(x, s) * G(be)) > mpf("0.1")),
        ("ccoef_bound: c_1 = -beta^2 = 1 at beta = i", c1, abs(c1 - 1) < mpf(10) ** -40),
        ("control_K_scale, two_cpow_I_half_ne_one: |2^(i/2) - 1| > 0", abs(two - 1), abs(two - 1) > mpf("0.1")),
        ("control_drop_neg_one: W > 0 at the six points", min(Ws), min(Ws) > 0),
        ("eq_prop4's hP at x = 0.5, 0.8, 0.9: |Phi(x)| < (sqrt 3/2) pi = 2.7207, Phi(1/2) = -0.5493", ph[0],
         max(abs(v) for v in ph) < sq and abs(sq - mpf("2.7207")) < mpf("5e-5") and
         abs(ph[0] + mpf("0.5493")) < mpf("5e-5")),
        ("wsum_le_of_geom: 1 + 2 + 2^2/2! = 5 > e^1", 5 - mp.e, 5 > mp.e),
        ("wsum_le_of_gevrey: 1 + (1/2)^1 = 3/2 > D = 1, and <= D/(1 - r/R) = 2", mpf(3) / 2, mpf(3) / 2 > 1),
        ("R_eventually: R(i, 1000) = G(i + 1001)/(1000! 1000^i) is near 1, not 2", abs(R1000),
         abs(R1000 - 1) < mpf("0.01")),
    ]
    fails = []
    for nm, v, ok in rows:
        if mutate == "true":
            ok = not ok
        print(f"{'ok  ' if ok else 'FAIL'} {nm}: {mp.nstr(v, 10)}")
        if not ok:
            fails.append(nm)
    return fails


def main():
    part, mut = opt("part", ""), opt("mut", "")
    mp.mp.dps = opt("dps", 80 if part in ("fn", "points") else 400)
    if part == "coef":
        fails = part_coef(mut)
    elif part == "fn":
        fails = part_fn(mut)
    elif part in ("growth", "closed"):
        fails = part_bounded(part, mut)
    elif part == "points":
        fails = part_points(opt("mutate", ""))
    else:
        raise SystemExit("--part=coef|fn|growth|closed|points")
    for f in fails[:40]:
        print("FAIL", f)
    print(f"{len(fails)} failures" if fails else f"PASS ({part})")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
