"""#1209 step 1: the c0 dependence of the regular-centre series.

(a) sympy: the 2 x 2 matrix of solver/dss.py `centre_series` has det = -c0^2 (k-1)(k-1+n); hp/src/model.rs writes it as c0 [mu] with det = c0^2 delta,
    delta = -(k-1)(k-1+n); both give the same p_k, m_k from the residuals r3, r4 (adjugate = c0 adj(mu)), so the factor in the quotient is 1/(c0 delta), not 1/c0^2.
(b) numpy: a transcription of hp's recursion (mu, invc, idel form) against solver/dss.py `centre_series`: (b1) omega 0, relative difference <= 1e-12 per order;
    (b2) omega 1.3, difference <= 10 x dss's own response to a rounding-size input change (criteria.md, Amendment 1). Control: a wrong idel (k for k-1) must fail both.
(c) numpy: the scaling of p_k, m_k with c0 at fixed p1: the exponent of c0 in each coefficient, log|P_k(l c0)/P_k(c0)| / log l for l = 1e-3 and 1e-4, against -(k-1); and
    the radius estimate r_k = (|P_k|)^(-1/k) against c0.
Exit 0 iff (a), (b), (c) hold and the control fires.
"""
import os
import sys

import numpy as np
import sympy as sp

sys.path.insert(0, os.path.join(os.environ.get("CODE1209", os.path.expanduser("~/Source/choptuik-large-d")), "solver"))
from dss import DSS  # noqa: E402

fails = []


def check(cond, msg):
    print(("ok   " if cond else "FAIL ") + msg, flush=True)
    if not cond:
        fails.append(msg)


# (a) symbolic
k, n, c, r3, r4 = sp.symbols("k n c r3 r4")
m11, m12, m21, m22 = c * (1 - k) - n * c / 2, -n * c / 2, n * c / 2, c * (k - 1) + n * c / 2
det = sp.factor(sp.expand(m11 * m22 - m12 * m21))
print("dss det =", det)
check(sp.simplify(det + c**2 * (k - 1) * (k - 1 + n)) == 0, "(a1) dss det = -c^2 (k-1)(k-1+n)")
mu11, mu12, mu21, mu22 = 1 - k - n / 2, -n / 2, n / 2, k - 1 + n / 2
delta = -(k - 1) * (k - 1 + n)
check(sp.simplify(sp.expand(mu11 * mu22 - mu12 * mu21) - delta) == 0, "(a2) det(mu) = delta = -(k-1)(k-1+n)")
check(all(sp.simplify(a - c * b) == 0 for a, b in ((m11, mu11), (m12, mu12), (m21, mu21), (m22, mu22))), "(a3) [m] = c [mu]")
P_dss, M_dss = (-r3 * m22 + r4 * m12) / det, (-r4 * m11 + r3 * m21) / det
P_hp, M_hp = (r4 * mu12 - r3 * mu22) / c / delta, (r3 * mu21 - r4 * mu11) / c / delta
check(sp.simplify(P_dss - P_hp) == 0 and sp.simplify(M_dss - M_hp) == 0, "(a4) p_k, m_k of dss = those of hp, both = (adj(mu) r) / (c0 delta)")
print("p_k =", sp.factor(sp.simplify(P_dss)), "; m_k =", sp.factor(sp.simplify(M_dss)))
# the mutation: a determinant with k in place of k - 1 must differ
check(sp.simplify(P_dss - (r4 * mu12 - r3 * mu22) / c / (-(k) * (k + n))) != 0, "(a5) control: delta with k for k - 1 differs")


# (b) hp's recursion, transcribed, against dss
def hp_series(D, p1, c0, omega, K, wrong=False):
    nn = D.n
    n1, nh = nn - 1.0, 0.5 * nn
    z = np.zeros_like(p1)
    pp = [z.copy() for _ in range(K + 1)]
    mm = [z.copy() for _ in range(K + 1)]
    aa = [z.copy() for _ in range(K + 1)]
    cc = [z.copy() for _ in range(K + 1)]
    q2 = [z.copy() for _ in range(K + 1)]
    a2 = [z.copy() for _ in range(K + 1)]
    aa[0] = np.ones_like(p1)
    cc[0] = c0.copy()
    pp[1] = p1.copy()
    mm[1] = -p1
    a2[0] = aa[0] * aa[0]
    invc = 1.0 / cc[0]

    def cs(A, B, kk, lo=0, hi=None):
        hi = kk if hi is None else hi
        s = 0.0
        for j in range(lo, hi + 1):
            s = s + A[j] * B[kk - j]
        return s

    def csw(A, B, kk, lo, hi, w):
        s = 0.0
        for j in range(lo, hi + 1):
            s = s + w(j) * A[j] * B[kk - j]
        return s

    for kk in range(2, K + 1):
        kf = float(kk)
        q2[kk] = cs(pp, pp, kk) + cs(mm, mm, kk)
        a2[kk] = cs(aa, aa, kk)
        s = cs(aa, q2, kk)
        t3 = cs(aa, a2, kk)
        aa[kk] = (0.5 * s - 0.5 * n1 * t3) / (kf + n1)
        a2[kk] = cs(aa, aa, kk)
        cc[kk] = cs(cc, a2, kk, 0, kk - 1) * n1 / kf
        dp = D.D(pp[kk - 1], omega)
        dm = D.D(mm[kk - 1], omega)
        s1p = csw(cc, pp, kk, 1, kk - 1, lambda i: float(kk - i))
        s1m = csw(cc, mm, kk, 1, kk - 1, lambda i: float(kk - i))
        xpx = (kf - 1.0) * pp[kk - 1] - s1p
        xmx = (kf - 1.0) * mm[kk - 1] + s1m
        xcxp = csw(cc, pp, kk, 1, kk, lambda j: float(j))
        xcxm = csw(cc, mm, kk, 1, kk, lambda j: float(j))
        cp, cm = cs(cc, pp, kk), cs(cc, mm, kk)
        cpm = cp + cm
        r3_ = dp + xpx - xcxp + cp - nh * cpm
        r4_ = dm + xmx + xcxm - cm + nh * cpm
        mu11_, mu12_, mu21_, mu22_ = (1.0 - kf) - nh, -nh, nh, (kf - 1.0) + nh
        kk_ = kf if wrong else kf - 1.0
        idel = 1.0 / (-(kk_ * (kk_ + nn)))
        pp[kk] = ((r4_ * mu12_ - r3_ * mu22_) * invc) * idel
        mm[kk] = ((r3_ * mu21_ - r4_ * mu11_) * invc) * idel
    return pp, mm, aa, cc


rng = np.random.default_rng(1209)
N, K = 64, 12
EPS = 2.220446049250313e-16
for Dd in (3.045, 3.030, 4.0):
    S = DSS(n=Dd - 2.0, N=N, Kc=K)
    th = 2 * np.pi * np.arange(N) / N
    p1 = (0.8 * np.sin(th) + 0.3 * np.sin(3 * th))[None, :]
    c0 = (0.6 * (1 + 0.2 * np.cos(2 * th)))[None, :]

    def rel(A, B, lo):
        return max(np.max(np.abs(A[f][kk][0] - B[f][kk])) / max(np.max(np.abs(A[f][kk][0])), 1e-300) for f in range(4) for kk in range(lo, K + 1))

    # (b1) omega = 0
    om0 = np.array([0.0])
    ref0 = S.centre_series(p1, c0, om0)
    err0 = rel(ref0, hp_series(S, p1[0], c0[0], om0, K), 1)
    check(err0 <= 1e-12, "(b1) D %.3f omega 0: hp recursion (transcribed) vs dss, worst relative difference %.2e <= 1e-12" % (Dd, err0))
    errb0 = rel(ref0, hp_series(S, p1[0], c0[0], om0, K, wrong=True), 2)
    check(errb0 > 1e-3, "(b1) D %.3f control: wrong delta differs by %.2e > 1e-3" % (Dd, errb0))
    # (b2) omega = 1.3, against the response of dss to rounding-size input changes
    om = np.array([1.3])
    ref = S.centre_series(p1, c0, om)
    got = hp_series(S, p1[0], c0[0], om, K)
    pert = S.centre_series(p1 * (1 + EPS * rng.uniform(-1, 1, p1.shape)), c0 * (1 + EPS * rng.uniform(-1, 1, c0.shape)), om)
    bad = hp_series(S, p1[0], c0[0], om, K, wrong=True)
    worst, fired = 0.0, False
    for f in range(4):
        for kk in range(2, K + 1):
            sc = np.max(np.abs(ref[f][kk][0]))
            e = np.max(np.abs(ref[f][kk][0] - pert[f][kk][0]))
            bound = max(10 * e, 1e-15 * sc)
            d = np.max(np.abs(ref[f][kk][0] - got[f][kk]))
            worst = max(worst, d / bound)
            fired |= np.max(np.abs(ref[f][kk][0] - bad[f][kk])) > 10 * e
    check(worst <= 1.0, "(b2) D %.3f omega 1.3: worst |dss - hp| / bound = %.3f <= 1 (bound = max(10 e, 1e-15 sup))" % (Dd, worst))
    check(fired, "(b2) D %.3f control: the wrong delta exceeds 10 e" % Dd)

# (c) scaling in c0
S = DSS(n=3.030 - 2.0, N=N, Kc=K)
th = 2 * np.pi * np.arange(N) / N
p1 = (0.8 * np.sin(th) + 0.3 * np.sin(3 * th))[None, :]
shape = (1 + 0.2 * np.cos(2 * th))[None, :]
om = np.array([1.3])
lams = [1e-2, 1e-3, 1e-4]
ser = {l: S.centre_series(p1, l * shape, om) for l in lams}
print("order  exponent of c0 in sup|p_k| (l 1e-3 to 1e-4)   expected -(k-1)    r_k = sup|p_k|^(-1/k) / c0bar at l = 1e-4")
for kk in range(2, K + 1):
    a, b = np.max(np.abs(ser[1e-3][0][kk])), np.max(np.abs(ser[1e-4][0][kk]))
    ex = np.log(b / a) / np.log(1e-4 / 1e-3)
    rk = b ** (-1.0 / kk) / 1e-4
    print("%3d    %.4f      %d        %.3f" % (kk, ex, -(kk - 1), rk))
    check(abs(ex + (kk - 1)) <= 1e-2 * kk, "(c) order %d: exponent %.4f within 0.01 k of %d" % (kk, ex, -(kk - 1)))
print("exit", 1 if fails else 0)
sys.exit(1 if fails else 0)
