"""Independent check of FORMAL.md row 8, Proposition 4 of paper/math (Proposition4.lean), in mpmath.

z = x^2, s = i mu omega (omega = 2 pi/1.64389375, mu = +-1) or random complex s, a = (1 + s)/2, b = (2 + s)/2,
Phi = ln x - ln(1 - x^2)/2, tau_l = Phi - i pi (l + 1/2), w(t) = 1 - z + z e^(-2t), q(t) = (1 - e^(-2t))/t.

(A) Step (iii)'s constant: H(u tau_l)(1 - u)^a, H = exp((1 + s)t + (s/2) log q - a log w) with both logarithms
    continued along the ray from u = 0 by unwrapping (no principal branch assumed), at 1 - u = 1e-13, equals the closed
    form hcl = exp((1 + s)tau - (s/2)(2 ln x + Log tau) - a(ln(2(1 - z)) + Log(-tau))) for l = 0, -1, mu = +-1 and
    x = 0.3, 0.5, 0.9; on the way the continued logs equal the principal ones and the signs of `ray_signs` hold.
(B) The singularities and constants: w(tau_l) = 0 and w'(tau_l) = 2(1 - z) for |l| <= 3; e^(2 tau_l) = z/(z - 1);
    `K_identity` x 2^(-s/2) hcl tau^(s + 1/2) = K_l x^2 (1 - x^2)^(-1-s), K_l = e^(-(2l+1) i pi (1+s)) 2^(-s-1/2),
    and `term_identity`, at random x and complex s, k.
(C) The l = -1 weight: |t_-1/t_0| = e^(-2 Im s (pi - arg tau_-1)) for every real k (t_l = K_l tau_l^(-(k+s+1/2)));
    the values 8e-5 (x = 0.5) and 5e-8 (x = 0.95) of the paper at mu = +1, above 1 at mu = -1; `weight_lt_one_iff` on
    random s; `term_conj` t_-1(conj s) = conj t_0(s).
(D) The late orders: exact y_k of y = x 2F1(a, b; (1 + 1/eps)/2; x^2) from the series, k <= 400 at 400 digits (and
    330, which must agree to 60 digits). A least-squares fit y_k/T_big = sum_j a_j/k^j + (T_small/T_big) sum_j b_j/k^j over
    k = 100, 102, ..., 400, J = 16, T_l = K_l x^2 (1 - x^2)^(-1-s) Gamma(k+s+1/2)/(Gamma(a)Gamma(b)) tau_l^(-(k+s+1/2)), gives
    a_0 = b_0 = 1: both constants K_0 and K_-1 are measured. y_k(-omega) = conj y_k(omega). At mu = -1 the l = 0 term
    alone (eq:prop4 as written) is off by more than 10^3 (`neg_one_term_not_small`); k |y_k/(T_0 + T_-1) - 1| <= 30.
(E) The hypothesis: 230 < e^(sqrt3 pi) < 231; 0.0656 < x_- < 0.0658, 0.9978 < x_+ < 0.9979; on a grid of x,
    |tau_0| < pi iff |Phi| < (sqrt3/2) pi iff x_- < x < x_+; the nearest points of Sing are tau_0, tau_-1 inside and
    +-i pi outside; x = 0.0659 satisfies the hypothesis (`control_interval`).
(F) The Gamma ratio R = Gamma(k+a)Gamma(k+b)/(Gamma(k+1)Gamma(k+s+1/2)) -> 1, with k(R - 1) -> s(1 - s)/4 (the rate,
    not proved in Lean, is numerical evidence here).
(G) Lemma product with a_k = k!(k+1)^p e^(ik)/rho_A^k, b_j = j! e^(2ij)/rho^j: k((ab)_k - b_0 a_k)/a_k -> b_1 rho_A e^(-i)
    for rho_A < rho; at rho_A = rho the ratio stays near 1 (`control_product`).

--mutate=negbranch (Log(-tau_0) = Log tau_0 - i pi in hcl), Ksign (K_0 with e^(+i pi (1+s))), weight (pi + arg in
(C)), Kminus (K_-1 with l = 0's exponential in (D)), gamma (Gamma(k + s) in (D) and (F)), oneterm (no l = -1 term in
(D)), interval (0.066 < x < 0.998 in (E)), radius (rho_A = rho in (G)): each must fail.
"""
import argparse
import random
import sys

import mpmath as mp

ap = argparse.ArgumentParser()
ap.add_argument("--mutate", default="", choices=["", "negbranch", "Ksign", "weight", "Kminus", "gamma", "oneterm",
                                                 "interval", "radius"])
mut = ap.parse_args().mutate
fails = []
random.seed(1135)
mp.mp.dps = 50
OMEGA = 2 * mp.pi / mp.mpf("1.64389375")
HALF = mp.mpf(1) / 2


def report(tag, ok, text):
    print(f"({tag}) {text}: {'OK' if ok else 'BAD'}", flush=True)
    if not ok:
        fails.append(tag)


def Phi(x):
    return mp.log(x) - mp.log(1 - x * x) / 2


def tau(x, l):
    return Phi(x) - 1j * mp.pi * (l + HALF)


def wf(x, t):
    return 1 - x * x + x * x * mp.exp(-2 * t)


def Kc(s, l):
    e = -(2 * l + 1)
    if mut == "Ksign" and l == 0:
        e = 1
    return mp.exp(e * 1j * mp.pi * (1 + s)) * mp.power(2, -s - HALF)


def hcl(x, s, l):
    t = tau(x, l)
    lneg = mp.log(-t)
    if mut == "negbranch" and l == 0:
        lneg = mp.log(t) - 1j * mp.pi
    return mp.exp((1 + s) * t - s / 2 * (2 * mp.log(x) + mp.log(t)) - (1 + s) / 2 * (mp.log(2 * (1 - x * x)) + lneg))


def rel(a, b):
    return abs(a / b - 1)


# (A) continuation along the ray
def h_ray(x, s, l, delta, N=3000):
    tl = tau(x, l)
    a = (1 + s) / 2
    u0 = mp.mpf("1e-8")
    us = [u0 + (mp.mpf(1) / 2 - u0) * i / N for i in range(N + 1)]
    us += [1 - (mp.mpf(1) / 2) * (2 * delta) ** (mp.mpf(i) / N) for i in range(1, N + 1)]
    Lq = Lw = None
    worst_branch, signs_ok = mp.mpf(0), True
    for u in us:
        t = u * tl
        qv, wv = (1 - mp.exp(-2 * t)) / t, wf(x, t)
        pq, pw = mp.log(qv), mp.log(wv)
        if Lq is None:
            Lq, Lw = pq, pw
        else:
            Lq += pq - Lq - 2j * mp.pi * mp.nint(mp.im(pq - Lq) / (2 * mp.pi))
            Lw += pw - Lw - 2j * mp.pi * mp.nint(mp.im(pw - Lw) / (2 * mp.pi))
        worst_branch = max(worst_branch, abs(Lq - pq), abs(Lw - pw))
        e = mp.exp(-2 * t)
        signs_ok = signs_ok and mp.im(1 - e) * mp.im(t) > 0 and mp.im(e) != 0
    u = us[-1]
    return mp.exp((1 + s) * u * tl + s / 2 * Lq - a * Lw) * mp.power(1 - u, a), worst_branch, signs_ok


worst, wb, sg_ok = mp.mpf(0), mp.mpf(0), True
for mu in (1, -1):
    s = 1j * mu * OMEGA
    for xs in ("0.3", "0.5", "0.9"):
        x = mp.mpf(xs)
        for l in (0, -1):
            hn, br, so = h_ray(x, s, l, mp.mpf("1e-13"))
            worst, wb, sg_ok = max(worst, rel(hn, hcl(x, s, l))), max(wb, br), sg_ok and so
report("A1", worst < 1e-9, f"H(u tau_l)(1 - u)^a continued along the ray -> hcl, worst rel. diff {mp.nstr(worst, 3)}")
report("A2", wb < 1e-40 and sg_ok, f"the continued logs of q and w are the principal ones on the ray (worst "
       f"{mp.nstr(wb, 3)}), Im(1 - e^(-2t)) Im t > 0 and Im e^(-2t) != 0")

# (B) singularities and constants
w1 = w2 = w3 = mp.mpf(0)
for _ in range(20):
    x = mp.mpf(random.uniform(0.05, 0.99))
    for l in range(-3, 4):
        t = tau(x, l)
        w1 = max(w1, abs(wf(x, t)))
        w2 = max(w2, abs(mp.diff(lambda v: wf(x, v), t) - 2 * (1 - x * x)))
        w3 = max(w3, abs(mp.exp(2 * t) - x * x / (x * x - 1)))
report("B1", w1 < 1e-40 and w2 < 1e-30 and w3 < 1e-35, f"w(tau_l) = 0, w'(tau_l) = 2(1 - z), e^(2 tau_l) = z/(z - 1) "
       f"({mp.nstr(w1, 2)}, {mp.nstr(w2, 2)}, {mp.nstr(w3, 2)})")
b1 = b2 = mp.mpf(0)
for _ in range(20):
    x = mp.mpf(random.uniform(0.05, 0.99))
    s = mp.mpc(random.uniform(-2, 2), random.uniform(-8, 8))
    k = mp.mpc(random.uniform(0, 50), random.uniform(-3, 3))
    for l in (0, -1):
        lhs = x * mp.power(2, -s / 2) * hcl(x, s, l) * mp.power(tau(x, l), s + HALF)
        rhs = Kc(s, l) * x ** 2 * mp.power(1 - x * x, -1 - s)
        b1 = max(b1, rel(lhs, rhs))
        lhs = x * mp.power(2, -s / 2) * hcl(x, s, l) * mp.power(tau(x, l), -k)
        b2 = max(b2, rel(lhs, rhs * mp.power(tau(x, l), -(k + s + HALF))))
report("B2", b1 < 1e-35 and b2 < 1e-35, f"K_identity and term_identity at random x, s, k (worst {mp.nstr(b1, 2)}, "
       f"{mp.nstr(b2, 2)})")

# (C) the weight of the l = -1 term
def wt_formula(x, s):
    th = mp.arg(tau(x, -1))
    return mp.exp(-2 * mp.im(s) * ((mp.pi + th) if mut == "weight" else (mp.pi - th)))


def term(x, s, l, k):
    return Kc(s, l) * mp.power(tau(x, l), -(k + s + HALF))


c1 = mp.mpf(0)
for _ in range(20):
    x = mp.mpf(random.uniform(0.05, 0.99))
    s = mp.mpc(random.uniform(-2, 2), random.uniform(-8, 8))
    for k in (1, 10, mp.mpf("100.5"), 1000):
        c1 = max(c1, rel(abs(term(x, s, -1, k)) / abs(term(x, s, 0, k)), wt_formula(x, s)))
report("C1", c1 < 1e-35, f"|t_-1/t_0| = e^(-2 Im s (pi - arg tau_-1)) for every real k (worst {mp.nstr(c1, 2)})")
vals = {(mu, xs): wt_formula(mp.mpf(xs), 1j * mu * OMEGA) for mu in (1, -1) for xs in ("0.5", "0.9", "0.95")}
print("    weights at mu = +1:", ", ".join(f"x {xs}: {mp.nstr(vals[(1, xs)], 4)}" for xs in ("0.5", "0.9", "0.95")),
      "; at mu = -1, x 0.5:", mp.nstr(vals[(-1, "0.5")], 4))
report("C2", 7.5e-5 < vals[(1, "0.5")] < 8.5e-5 and 4.5e-8 < vals[(1, "0.95")] < 5.5e-8
       and all(vals[(-1, xs)] > 1 for xs in ("0.5", "0.9", "0.95")),
       "the paper's 8e-5 (x = 0.5) and 5e-8 (x = 0.95) at mu = +1; above 1 at mu = -1")
c3 = all((wt_formula(mp.mpf(random.uniform(0.05, 0.99)), s) < 1) == (mp.im(s) > 0)
         for s in (mp.mpc(random.uniform(-2, 2), random.uniform(-8, 8)) for _ in range(200)))
report("C3", c3, "weight_lt_one_iff: the weight is below 1 exactly when Im s > 0, on 200 random s")
c4 = mp.mpf(0)
for _ in range(20):
    x = mp.mpf(random.uniform(0.05, 0.99))
    s = mp.mpc(random.uniform(-2, 2), random.uniform(-8, 8))
    k = mp.mpf(random.uniform(0, 50))
    c4 = max(c4, rel(term(x, mp.conj(s), -1, k), mp.conj(term(x, s, 0, k))))
report("C4", c4 < 1e-35, f"term_conj: t_-1(conj s) = conj t_0(s) for real k (worst {mp.nstr(c4, 2)})")


# (D) the late orders
def ycoef(x, s, K):
    a, b = (1 + s) / 2, (2 + s) / 2
    e = [mp.mpf(1)] + [mp.mpf(0)] * K  # eps-coefficients of prod_{i<j} 1/(1 + (2i+1) eps), updated in place
    y = [mp.mpc(0)] * (K + 1)
    T = mp.mpc(1)
    for j in range(K + 1):
        if j:
            for m in range(1, K + 1):
                e[m] = e[m] - (2 * j - 1) * e[m - 1]
            T = T * (a + j - 1) * (b + j - 1) / j
        c = T * 2 ** j * x ** (2 * j + 1)
        for m in range(K - j + 1):
            y[j + m] += c * e[m]
    return y


KMAX, J, K0, K1 = 400, 16, 100, 30
DLO, DHI = 330, 400  # the sum loses up to 256 digits at x = 0.9, k = 400 (loss_yk.py)
mp.mp.dps = DLO
OMEGA = 2 * mp.pi / mp.mpf("1.64389375")
ylo = {(mu, xs): ycoef(mp.mpf(xs), 1j * mu * OMEGA, KMAX) for mu in (1, -1) for xs in ("0.5", "0.9")}
mp.mp.dps = DHI
OMEGA = 2 * mp.pi / mp.mpf("1.64389375")
HALF = mp.mpf(1) / 2
ys = {(mu, xs): ycoef(mp.mpf(xs), 1j * mu * OMEGA, KMAX) for mu in (1, -1) for xs in ("0.5", "0.9")}
dig = max(rel(ylo[key][k], ys[key][k]) for key in ys for k in range(K1, KMAX + 1))
conj_ok = max(rel(ys[(-1, xs)][k], mp.conj(ys[(1, xs)][k])) for xs in ("0.5", "0.9") for k in range(1, KMAX + 1))
report("D0", dig < 1e-60 and conj_ok < 1e-300, f"y_k at {DLO} and {DHI} digits agree to {mp.nstr(dig, 2)} for "
       f"k >= {K1}; y_k(-omega) = conj y_k(omega) to {mp.nstr(conj_ok, 2)}")


def T_table(x, s, l):
    """T_l(k) for K1 <= k <= KMAX, by the recurrences of Gamma and of the power of tau_l."""
    a, b = (1 + s) / 2, (2 + s) / 2
    Kl = Kc(s, l)
    if mut == "Kminus" and l == -1:
        Kl = mp.exp(-1j * mp.pi * (1 + s)) * mp.power(2, -s - HALF)
    sh = s if mut == "gamma" else s + HALF
    t = tau(x, l)
    cur = Kl * x ** 2 * mp.power(1 - x * x, -1 - s) / (mp.gamma(a) * mp.gamma(b)) * mp.gamma(K1 + sh) \
        * mp.power(t, -(K1 + s + HALF))
    out = {}
    for k in range(K1, KMAX + 1):
        out[k] = cur
        cur = cur * (k + sh) / t
    return out


worst_a0 = worst_b0 = mp.mpf(0)
one_term_min, two_term_max = mp.inf, mp.mpf(0)
for (mu, xs), y in ys.items():
    x, s = mp.mpf(xs), 1j * mu * OMEGA
    T0, Tm = T_table(x, s, 0), T_table(x, s, -1)
    rows, rhs = [], []
    for k in range(K0, KMAX + 1, 2):
        big, small = (T0[k], Tm[k]) if abs(T0[k]) > abs(Tm[k]) else (Tm[k], T0[k])
        kj = [mp.mpf(k) ** (-j) for j in range(J + 1)]
        rows.append(kj + ([small / big * v for v in kj] if mut != "oneterm" else []))
        rhs.append(y[k] / big)
    A, B = mp.matrix(rows), mp.matrix(rhs)
    c = mp.lu_solve(A.H * A, A.H * B)
    a0 = c[0]
    b0 = c[J + 1] if mut != "oneterm" else mp.mpf(1)
    worst_a0, worst_b0 = max(worst_a0, abs(a0 - 1)), max(worst_b0, abs(b0 - 1))
    print(f"    mu {mu:+d} x {xs}: a0 - 1 = {mp.nstr(a0 - 1, 3)}, b0 - 1 = {mp.nstr(b0 - 1, 3)}, a1 = {mp.nstr(c[1], 6)}")
    for k in range(K1, KMAX + 1):
        two_term_max = max(two_term_max, k * abs(y[k] / (T0[k] + Tm[k]) - 1))
        if mu == -1 and xs == "0.5" and k >= K0:
            one_term_min = min(one_term_min, abs(y[k] / T0[k] - 1))
report("D1", worst_a0 < 1e-12 and worst_b0 < 1e-9, f"the fit over k = {K0}..{KMAX} measures both constants: "
       f"|a0 - 1| <= {mp.nstr(worst_a0, 2)}, |b0 - 1| <= {mp.nstr(worst_b0, 2)}")
report("D2", one_term_min > 1e3, f"mu = -1, x = 0.5: the l = 0 term alone misses y_k by a factor of at least "
       f"{mp.nstr(one_term_min, 4)} over k = {K0}..{KMAX}")
report("D3", two_term_max <= 30, f"k |y_k/(T_0 + T_-1) - 1| <= {mp.nstr(two_term_max, 4)} over k = {K1}..{KMAX}")

# (E) the hypothesis
mp.mp.dps = 50
HALF = mp.mpf(1) / 2
E3 = mp.exp(mp.sqrt(3) * mp.pi)
xm, xp = 1 / mp.sqrt(1 + E3), 1 / mp.sqrt(1 + 1 / E3)
print(f"    e^(sqrt3 pi) = {mp.nstr(E3, 9)}, x_- = {mp.nstr(xm, 9)}, x_+ = {mp.nstr(xp, 9)}")
report("E1", 230 < E3 < 231 and 0.0656 < xm < 0.0658 and 0.9978 < xp < 0.9979, "230 < e^(sqrt3 pi) < 231, "
       "0.0656 < x_- < 0.0658, 0.9978 < x_+ < 0.9979")
lo, hi = (mp.mpf("0.066"), mp.mpf("0.998")) if mut == "interval" else (xm, xp)
grid = [mp.mpf(i) / 4000 for i in range(1, 4000)] + [mp.mpf("0.0659"), mp.mpf("0.06565"), mp.mpf("0.99785")]
bad, near_bad = [], []
for x in grid:
    P = Phi(x)
    inside = abs(P) < mp.sqrt(3) / 2 * mp.pi
    if not ((abs(tau(x, 0)) < mp.pi) == inside == (lo < x < hi)):
        bad.append(float(x))
    pts = {("tau", l): tau(x, l) for l in range(-6, 6)}
    pts.update({("ipi", m): 1j * mp.pi * m for m in range(-6, 7) if m})
    dmin = min(abs(v) for v in pts.values())
    near = {key for key, v in pts.items() if abs(v) - dmin < mp.mpf("1e-30")}
    if near != ({("tau", 0), ("tau", -1)} if inside else {("ipi", 1), ("ipi", -1)}):
        near_bad.append(float(x))
report("E2", not bad, f"|tau_0| < pi iff |Phi| < (sqrt3/2) pi iff x_- < x < x_+ on {len(grid)} points"
       + (f" (fails at {bad[:3]})" if bad else ""))
report("E3", not near_bad, "the nearest points of Sing are tau_0, tau_-1 inside and +-i pi outside")
x = mp.mpf("0.0659")
report("E4", abs(Phi(x)) < mp.sqrt(3) / 2 * mp.pi and not x > mp.mpf("0.066"),
       "x = 0.0659 satisfies the hypothesis and lies outside 0.066 < x < 0.998")

# (F) the Gamma ratio
fr, c1k = [], None
for k in (10 ** 3, 10 ** 4, 10 ** 6):
    s = 1j * OMEGA
    a, b = (1 + s) / 2, (2 + s) / 2
    g = mp.loggamma(k + s) if mut == "gamma" else mp.loggamma(k + s + HALF)
    R = mp.exp(mp.loggamma(k + a) + mp.loggamma(k + b) - mp.loggamma(k + 1) - g)
    fr.append(k * abs(R - 1))
    c1k = k * (R - 1)
c1 = s * (1 - s) / 4
report("F1", max(fr) < 10 and abs(c1k - c1) < 1e-4, "k |Gamma ratio - 1| at k = 1e3, 1e4, 1e6: "
       + ", ".join(mp.nstr(v, 5) for v in fr) + f"; k(R - 1) at k = 1e6 is {mp.nstr(c1k, 6)}, s(1 - s)/4 = "
       + mp.nstr(c1, 6))

# (G) Lemma product
def prod_ratio(rhoA, rho, p, k):
    a = [mp.factorial(j) * (j + 1) ** p * mp.expj(j) / rhoA ** j for j in range(k + 1)]
    b = [mp.factorial(j) * mp.expj(2 * j) / rho ** j for j in range(k + 1)]
    ab = mp.fsum(b[j] * a[k - j] for j in range(k + 1))
    return k * (ab - b[0] * a[k]) / a[k], b[1] * rhoA * mp.expj(-1)


rhoA, rho = mp.mpf("1.6"), (mp.mpf("1.6") if mut == "radius" else mp.pi)
g1 = [prod_ratio(rhoA, rho, mp.mpf("-0.5"), k) for k in (100, 400)]
report("G1", all(abs(v - lim) < 12 * lim_abs / k for (v, lim), k, lim_abs in
                 zip(g1, (100, 400), (abs(g1[0][1]),) * 2)),
       "k((ab)_k - b_0 a_k)/a_k -> b_1 rho_A e^(-i) at rho_A = 1.6 < rho = pi: " +
       ", ".join(mp.nstr(abs(v - lim), 3) for v, lim in g1))
g2 = [abs(prod_ratio(mp.mpf(1), mp.mpf(1), 0, k)[0]) / k for k in (100, 400)]
report("G2", all(0.5 < v < 1.5 for v in g2), "control: at rho_A = rho = 1, p = 0, |(ab)_k - b_0 a_k|/|a_k| stays near 1: "
       + ", ".join(mp.nstr(v, 5) for v in g2))

print("PASS" if not fails else f"FAIL: {fails}")
sys.exit(1 if fails else 0)
