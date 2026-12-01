"""Independent check of row 16 part A (D_entire.md section 6, lean/DSS/DarbouxSigma.lean) with mpmath at 50 digits.

The sequences T^+-, d1, s1, g^[0], g^[2], b_j and d3 are rebuilt here from the recursion of exact_sigma.sequences
(the two s-steps), in mpmath rather than arb; R_j from its definition with mpmath's gamma and digamma (no recurrence);
F, G and phi are exact_sigma._sym_tail's sympy expressions, evaluated by lambdify. It shares with the Lean file only
these definitions (Lean's symF, symG are transcribed from _sym_tail), not its proofs or its arithmetic.

 1. base_j T_j = K = 1/(Gamma(a) Gamma(b)), T_j = (a)_j (b)_j / j!            j <= 40
 2. d3_{j+1} = a_j d3_j - b_j and d3_j = -T_j sum_{i<j} b_i/T_{i+1}          j <= 40
 3. (R_{j+1} - R_j)/K = -b_j/T_{j+1} + E2 d0^- (rho_{j+1} - rho_j) + h2 d0 (1/(a+j) + 1/(b+j))
 4. (R_{j+1} - R_j)/K = F(j) + rho_j G(j) - rest_j/T_{j+1}, rest_j the left-out terms        2 <= j <= 40
 5. |rho_j| = 1, rho_{j+1} - rho_j = phi_j rho_j, phi_j = -i w (2j + 3/2)/((j + a)(j + b)) = _sym_tail's phi
 6. j^2 F -> i(7 - w^2 - 2iw)/8, j^2 G -> i(7 - w^2 + 5iw)/16: |j^2 F - lim| <= 50 w-scale/j at j = 1e6, 1e7
 7. m + 1/2 <= r_m <= m + 1 + w^2/(4(m + 1)); r_m <= r_{m+1} for m >= 1 on a grid of w^2 <= 20; and the two
    controls: r_0 > r_1 at w = 4, r_1 > r_2 at w = 6
 8. t_l t_{n-l} <= t_1 t_{n-1} (1 <= l <= n-1), t_{l+1} t_{n-l-1} <= t_l t_{n-l} (1 <= l, 2l + 1 <= n), n <= 60
 9. t_{j-k} prod_{q<=k} (j - q + 1/2) <= t_{j+1}, k <= j <= 60
10. sum_{i<=n} rho_{J+i} G(J+i) = rho_{J+n+1} Q_{J+n} - rho_J Q_J + sum_{i<n} rho_{J+i+1}(Q_{J+i} - Q_{J+i+1}),
    Q = G/phi, and |Q_j| -> 0 (|Q| at j = 1e6 below 1e-5)
It prints w^2 at 1.01 omega_inf (omega_inf = 3.82213590, README.md), which must lie below 20.

--mutate=base (Gamma(j+2) in base), bsign (+b_j in the Darboux step), h2 (h2 = 1/2), rest (rest without its i = 3
terms), phi (2j + 1/2 in phi), limG (j^2 G -> .../8), mono (monotonicity tested to w^2 <= 40), logconv (l = 0 allowed),
ratio (j - q + 1 in the product), sbp (+rho_J Q_J): each must fail. Exit 0 when every check passes, 1 otherwise.
"""
import argparse
import os
import sys

import mpmath as mp
import sympy as sp

mp.mp.dps = 50
ap = argparse.ArgumentParser()
MUT = ["", "base", "bsign", "h2", "rest", "phi", "limG", "mono", "logconv", "ratio", "sbp"]
ap.add_argument("--mutate", default="", choices=MUT)
mut = ap.parse_args().mutate
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "solver", "proof"))
import exact_sigma  # noqa: E402

fails = []
TOL = mp.mpf("1e-35")
i_ = mp.mpc(0, 1)


def check(ok, what):
    if not ok:
        fails.append(what)
        print("FAIL", what)


Fs, Gs, phis = exact_sigma._sym_tail()
jj, ww = exact_sigma.jj, exact_sigma.ww
Ff = sp.lambdify((jj, ww), Fs, modules="mpmath")
Gf = sp.lambdify((jj, ww), Gs, modules="mpmath")
phif = sp.lambdify((jj, ww), phis, modules="mpmath")


def seqs(w, N):
    a, b = (1 + i_ * w) / 2, (2 + i_ * w) / 2
    am, bm = (1 - i_ * w) / 2, (2 - i_ * w) / 2
    Tp, Tm = [mp.mpc(1)], [mp.mpc(1)]
    for l in range(N + 3):
        Tp.append(Tp[-1] * (l + a) * (l + b) / (l + 1))
        Tm.append(Tm[-1] * (l + am) * (l + bm) / (l + 1))
    d1 = {1: [-i_ * t for t in Tp], -1: [i_ * t for t in Tm]}
    s = {1: i_ * w, -1: -i_ * w}
    s1 = {mu: [(2 * l + 1 + s[mu]) * d1[mu][l] for l in range(N + 3)] for mu in (1, -1)}
    g = {0: [mp.mpc(0)], 2: [mp.mpc(0)]}
    for m in range(1, N + 3):
        g[0].append(sum(d1[1][i] * d1[-1][m - 1 - i] + d1[-1][i] * d1[1][m - 1 - i] for i in range(m)) / (8 * m))
        g[2].append(sum(d1[1][i] * d1[1][m - 1 - i] for i in range(m)) / (8 * m))
    chan = ((0, 1), (2, -1))
    Ss = [sum(g[nu][i] * s1[mu][j - i] for nu, mu in chan for i in range(1, j + 1)) for j in range(N + 2)]
    Sd = [sum(g[nu][i] * d1[mu][n - i] for nu, mu in chan for i in range(1, n + 1)) for n in range(N + 3)]
    c = [(2 * j + 2 + i_ * w) / (4 * (j + 1)) for j in range(N + 2)]
    bj = [c[j] * Ss[j] + Sd[j + 1] for j in range(N + 2)]
    d3 = [mp.mpc(0)]
    for j in range(N + 1):
        d3.append((2 * j + 2 + i_ * w) * ((2 * j + 1 + i_ * w) * d3[j] - Ss[j]) / (4 * (j + 1)) - Sd[j + 1])

    def rest(j):
        lo = 4 if mut == "rest" else 3
        r = c[j] * sum(g[nu][i] * s1[mu][j - i] for nu, mu in chan for i in range(lo, j + 1))
        r += sum(g[nu][i] * d1[mu][j + 1 - i] for nu, mu in chan for i in range(lo, j + 1))
        r += sum(d1[1][l] * d1[-1][j - l] + d1[-1][l] * d1[1][j - l] for l in range(1, j)) / (8 * (j + 1)) * d1[1][0]
        r += sum(d1[1][l] * d1[1][j - l] for l in range(1, j)) / (8 * (j + 1)) * d1[-1][0]
        return r
    return a, b, Tp, Tm, d1, bj, d3, rest


OMI = mp.mpf("3.82213590")
W_ID = [mp.mpf("0.7"), mp.mpf("0.99") * OMI, OMI, mp.mpf("1.01") * OMI, mp.mpf("4.4"), mp.mpf("-2.3")]
N = 40
for w in W_ID:
    a, b, Tp, Tm, d1, bj, d3, rest = seqs(w, N)
    K = 1 / (mp.gamma(a) * mp.gamma(b))
    sh = 2 if mut == "base" else 1
    base = [mp.gamma(j + sh) / (mp.gamma(a + j) * mp.gamma(b + j)) for j in range(N + 2)]
    h2 = mp.mpf(1) / 2 if mut == "h2" else mp.mpf(1) / 4
    E2 = 1 / (8 * i_ * w)
    R = [base[j] * (d3[j] + E2 * d1[-1][j]) + h2 * (mp.digamma(a + j) + mp.digamma(b + j)) * (-i_) * K
         for j in range(N + 2)]
    rho = [Tm[j] / Tp[j] for j in range(N + 3)]
    sb = -1 if mut == "bsign" else 1
    for j in range(N + 1):
        check(abs(base[j] * Tp[j] - K) < TOL * abs(K), "1 base T = K, w %s j %d" % (w, j))
        check(abs(Tp[j] - mp.rf(a, j) * mp.rf(b, j) / mp.factorial(j)) < TOL * abs(Tp[j]), "1 Pochhammer j %d" % j)
        check(abs(d3[j + 1] - ((j + a) * (j + b) / (j + 1) * d3[j] - sb * bj[j])) < TOL * (1 + abs(d3[j + 1])),
              "2 d3 step, w %s j %d" % (w, j))
        dar = -Tp[j] * mp.fsum(bj[i] / Tp[i + 1] for i in range(j))
        check(abs(d3[j] - dar) < TOL * (1 + abs(d3[j])), "2 Darboux, w %s j %d" % (w, j))
        dRK = (R[j + 1] - R[j]) / K
        inc = -bj[j] / Tp[j + 1] + E2 * i_ * (rho[j + 1] - rho[j]) + mp.mpf(1) / 4 * (-i_) * (1 / (a + j) + 1 / (b + j))
        check(abs(dRK - inc) < TOL, "3 increment, w %s j %d" % (w, j))
        if j >= 2:
            sp_ = Ff(j, w) + rho[j] * Gf(j, w) - rest(j) / Tp[j + 1]
            check(abs(dRK - sp_) < TOL, "4 split, w %s j %d: %s" % (w, j, mp.nstr(abs(dRK - sp_), 5)))
        check(abs(abs(rho[j]) - 1) < TOL, "5 |rho| = 1, j %d" % j)
        c32 = mp.mpf(1) / 2 if mut == "phi" else mp.mpf(3) / 2
        ph = -i_ * w * (2 * j + c32) / ((j + a) * (j + b))
        check(abs(rho[j + 1] - rho[j] - ph * rho[j]) < TOL, "5 rho step, w %s j %d" % (w, j))
        check(abs(ph - phif(j, w)) < TOL, "5 phi = _sym_tail's phi, w %s j %d" % (w, j))
    print("w %-12s 1-5 done; split residual at j = 2..40 max %s" % (
        mp.nstr(w, 9), mp.nstr(max(abs((R[j + 1] - R[j]) / K - Ff(j, w) - rho[j] * Gf(j, w) + rest(j) / Tp[j + 1])
                                   for j in range(2, N + 1)), 3)))

# 6. limits
for w in (mp.mpf("0.7"), OMI, mp.mpf("4.4")):
    LF = i_ * (7 - w ** 2 - 2 * i_ * w) / 8
    LG = i_ * (7 - w ** 2 + 5 * i_ * w) / (8 if mut == "limG" else 16)
    for j in (10 ** 6, 10 ** 7):
        eF, eG = abs(j ** 2 * Ff(j, w) - LF), abs(j ** 2 * Gf(j, w) - LG)
        sc = 50 * (1 + w ** 4) / j
        check(eF < sc and eG < sc, "6 limits, w %s j %d: %s %s" % (w, j, mp.nstr(eF, 3), mp.nstr(eG, 3)))
    print("6 w %-10s |j^2 F - lim|, |j^2 G - lim| at 1e7: %s %s" % (
        mp.nstr(w, 9), mp.nstr(abs(10 ** 14 * Ff(10 ** 7, w) - LF), 3), mp.nstr(abs(10 ** 14 * Gf(10 ** 7, w) - LG), 3)))


# 7-9. r_m, t_l
def r(w, m):
    return abs((m + (1 + i_ * w) / 2) * (m + (2 + i_ * w) / 2) / (m + 1))


def t(w, l):
    p = mp.mpf(1)
    for m in range(l):
        p *= r(w, m)
    return p


wmax2 = 40 if mut == "mono" else 20
WG = [mp.sqrt(mp.mpf(wmax2) * k / 200) for k in range(201)]
nmono = 0
for w in WG:
    for m in range(0, 120):
        check(m + mp.mpf(1) / 2 <= r(w, m) * (1 + TOL), "7 r >= m + 1/2, w %s m %d" % (w, m))
        check(r(w, m) <= (m + 1 + w ** 2 / (4 * (m + 1))) * (1 + TOL), "7 r <= ..., w %s m %d" % (w, m))
        if m >= 1:
            nmono += 1
            check(r(w, m) <= r(w, m + 1) * (1 + TOL), "7 r monotone, w^2 %s m %d" % (mp.nstr(w ** 2, 5), m))
check(r(4, 0) > r(4, 1) and r(6, 1) > r(6, 2), "7 controls r_0 > r_1 at w = 4, r_1 > r_2 at w = 6")
print("7 r bounds on %d w-points, m < 120; monotone pairs %d; r0^2(4) = %s, r1^2(6) = %s, r2^2(6) = %s" % (
    len(WG), nmono, mp.nstr(r(4, 0) ** 2, 8), mp.nstr(r(6, 1) ** 2, 8), mp.nstr(r(6, 2) ** 2, 8)))
print("7 at omega_inf: r_0 = %s, r_1 = %s (D_entire.md 6.3: 4.26 > 3.36)" % (mp.nstr(r(OMI, 0), 3), mp.nstr(r(OMI, 1), 3)))
lmin = 0 if mut == "logconv" else 1
ncv = 0
for w in [mp.mpf(4), OMI, mp.mpf("0.3"), mp.sqrt(20)]:
    T = [t(w, l) for l in range(62)]
    for n in range(2, 61):
        for l in range(lmin, n):
            ncv += 1
            check(T[l] * T[n - l] <= T[1] * T[n - 1] * (1 + TOL), "8 ends, w %s l %d n %d" % (w, l, n))
            if 2 * l + 1 <= n:
                check(T[l + 1] * T[n - l - 1] <= T[l] * T[n - l] * (1 + TOL), "8 logconv, w %s l %d n %d" % (w, l, n))
    for j in range(61):
        for k in range(j + 1):
            pr = mp.mpf(1)
            for q in range(k + 1):
                pr *= j - q + (1 if mut == "ratio" else mp.mpf(1) / 2)
            check(T[j - k] * pr <= T[j + 1] * (1 + TOL), "9 ratio, w %s j %d k %d" % (w, j, k))
print("8-9 log-convexity and ratio bound: %d (l, n) pairs on 4 w" % ncv)

# 10. SBP
for w in (mp.mpf("0.7"), OMI):
    rho_ = lambda j: (mp.rf((1 - i_ * w) / 2, j) * mp.rf((2 - i_ * w) / 2, j)  # noqa: E731
                      / (mp.rf((1 + i_ * w) / 2, j) * mp.rf((2 + i_ * w) / 2, j)))
    Q = lambda j: Gf(j, w) / phif(j, w)  # noqa: E731
    for J in (2, 5, 17):
        for n in (0, 1, 7, 30):
            lhs = mp.fsum(rho_(J + i) * Gf(J + i, w) for i in range(n + 1))
            sgn = 1 if mut == "sbp" else -1
            rhs = (rho_(J + n + 1) * Q(J + n) + sgn * rho_(J) * Q(J)
                   + mp.fsum(rho_(J + i + 1) * (Q(J + i) - Q(J + i + 1)) for i in range(n)))
            check(abs(lhs - rhs) < TOL, "10 SBP, w %s J %d n %d: %s" % (w, J, n, mp.nstr(abs(lhs - rhs), 3)))
    q6 = abs(Q(10 ** 6))
    check(q6 < mp.mpf("1e-5"), "10 Q -> 0, w %s: |Q(1e6)| = %s" % (w, q6))
    print("10 w %-10s SBP at J in (2, 5, 17), n in (0, 1, 7, 30); |Q(1e6)| = %s" % (mp.nstr(w, 9), mp.nstr(q6, 4)))

w2 = (mp.mpf("1.01") * OMI) ** 2
check(w2 < 20, "w^2 at 1.01 omega_inf below 20")
print("w^2 at 1.01 omega_inf = %s (r_mono needs w^2 <= 20)" % mp.nstr(w2, 6))
print("mutate=%s: %d failures" % (mut or "none", len(fails)))
sys.exit(1 if fails else 0)
