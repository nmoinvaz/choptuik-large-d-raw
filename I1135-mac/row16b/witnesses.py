"""Points at which the MustFail1135u statements are false (the numbers their docstrings quote). Run from
lean/scratch1135/r16b/. The definitions are transcribed from DSS/DarbouxSigma*.lean and DSS/Route3*.lean."""
import mpmath as mp

mp.mp.dps = 40
I = mp.mpc(0, 1)
OMI = 2 * mp.pi / mp.mpf("1.64389375")


def T(w, lam, l):
    al, be = (1 + I * lam * w) / 2, (2 + I * lam * w) / 2
    r = mp.mpc(1)
    for m in range(l):
        r *= (m + al) * (m + be) / (m + 1)
    return r


def d1(w, lam, l):
    return -I * lam * T(w, lam, l)


def s1(w, lam, l):
    return (2 * l + 1 + I * lam * w) * d1(w, lam, l)


def g0(w, m):
    return mp.fsum(d1(w, 1, i) * d1(w, -1, m - 1 - i) + d1(w, -1, i) * d1(w, 1, m - 1 - i) for i in range(m)) / (8 * m)


def g2(w, m):
    return mp.fsum(d1(w, 1, i) * d1(w, 1, m - 1 - i) for i in range(m)) / (8 * m)


def t(w, l):
    return abs(T(w, 1, l))


def invk(x, k):
    p = mp.mpf(1)
    for q in range(k + 1):
        p *= 1 - (q - mp.mpf(1) / 2) * x
    return 1 / p


def gam(t1):
    return 3 * (2 + t1) / 8


def PA(om, t1, t2, t3, x):
    g = gam(t1)
    return (g / 3 * t2 * (2 - 5 * x + om * x) * invk(x, 3) + g / 4 * (2 + om * x) * (1 - 6 * x) * t3 * invk(x, 4)
            + g * (5 + om) * t2 * (x * x / (1 - 2 * x)) * invk(x, 3) + g * (3 + om) * t1 * (x / (1 - x)) * invk(x, 2)
            + g * (1 + om) * invk(x, 1))


def PB(t1, t2, t3, x):
    g = gam(t1)
    return (g / 3 * t2 * invk(x, 2) + g / 4 * t3 * (1 - 5 * x) * invk(x, 3) + g * t2 * (x / (1 - x)) * invk(x, 2)
            + g * t1 * invk(x, 1))


def PC(t1, t2, x):
    return mp.mpf(3) / 8 / (1 + x) * (2 * t1 * invk(x, 1) + (1 - 3 * x) * t2 * invk(x, 2))


print("B t_le_ratio, w 0, j 2, k 0: t2 = %s, t3 (1/2)^1 invk(1/2, 0) = %s, with (1/2)^2: %s" % (
    t(0, 2), t(0, 3) * mp.mpf(1) / 2 * invk(mp.mpf(1) / 2, 0), t(0, 3) / 4 * invk(mp.mpf(1) / 2, 0)))
print("B iv_pos: invk(1, 2) = %s" % invk(1, 2))
print("B g at w 0: g0(1) %s g2(1) %s g0(2) %s g2(2) %s" % (g0(0, 1), g2(0, 1), g0(0, 2), g2(0, 2)))
w, j = mp.mpf(0), 10
x = mp.mpf(1) / j
t1, t2, t3, tj1 = t(w, 1), t(w, 2), t(w, 3), t(w, j + 1)
ssr = abs(mp.fsum(g0(w, i) * s1(w, 1, j - i) + g2(w, i) * s1(w, -1, j - i) for i in range(3, j + 1)))
sdr = abs(mp.fsum(g0(w, i) * d1(w, 1, j + 1 - i) + g2(w, i) * d1(w, -1, j + 1 - i) for i in range(3, j + 1)))
cs = (mp.fsum(d1(w, 1, l) * d1(w, -1, j - l) + d1(w, -1, l) * d1(w, 1, j - l) for l in range(1, j)) / (8 * (j + 1))
      * d1(w, 1, 0) + mp.fsum(d1(w, 1, l) * d1(w, 1, j - l) for l in range(1, j)) / (8 * (j + 1)) * d1(w, -1, 0))
print("B w 0, j 10: |SsR| = %s against t11 x^30 PA = %s" % (mp.nstr(ssr, 6), mp.nstr(tj1 * x ** 30 * PA(0, t1, t2, t3, x), 6)))
print("B w 0, j 10: |SdR| = %s against t11 x^30 PB = %s" % (mp.nstr(sdr, 6), mp.nstr(tj1 * x ** 30 * PB(t1, t2, t3, x), 6)))
print("B w 0, j 10: |C| = %s against t11 x^30 PC = %s" % (mp.nstr(abs(cs), 6), mp.nstr(tj1 * x ** 30 * PC(t1, t2, x), 6)))
print("B rest_sum/tsum: 4.332/800^3 = %s against 110.3/799^4 = %s" % (
    mp.nstr(mp.mpf("4.332") / 800 ** 3, 4), mp.nstr(mp.mpf("110.3") / 799 ** 4, 4)))


# ---- C: the closed forms of DarbouxSigmaC
def NGu(u, m):
    return 8 * (-u ** 2 - 5 * u - 7) * m ** 3 + 4 * (u + 1) * (4 * u + 15) * m ** 2 + 2 * (-7 * u ** 2 - 12 * u - 2) * m \
        + 3 * u * (u + 1) * (u + 2)


def DGu(u, m):
    return 4 * I * (2 * m - u) * (2 * m + u + 2) * (2 * m + u + 1) * (2 * m - u - 2) * (2 * m - u - 1)


def dq(u, m):
    return u * (4 * m + 3) * (2 * m - u) * (2 * m - u - 1) * (2 * m - u - 2)


def Qr(u, m):
    return NGu(u, m) / dq(u, m)


def ph(u, m):
    return -2 * u * (4 * m + 3) / ((2 * m + 1 + u) * (2 * m + 2 + u))


def Q1r(u, m):
    return (Qr(u, m - 1) - Qr(u, m)) / ph(u, m)


def G2r(u, m):
    return Q1r(u, m - 1) - Q1r(u, m)


def D2(u, m):
    p = mp.mpc(1)
    for c in range(7):
        p *= 2 * m - u - c
    return -u ** 2 * (4 * m - 5) * (4 * m - 1) ** 2 * (4 * m + 3) ** 2 * p


DLX = 16 * (4 - mp.mpf(5) / 802) * (4 - mp.mpf(1) / 802) ** 2 * 2
for c in range(1, 7):
    DLX *= 2 - mp.mpf(c) / 802
print("C NGu(i, 2) = %s, so symG(1, 2) != 0; Qr(i, 2) = %s" % (mp.nstr(NGu(I, 2), 6), mp.nstr(Qr(I, 2), 6)))
print("C Q1r(1, 10) = %s; G2r(1, 10) = %s" % (mp.nstr(Q1r(1, 10), 6), mp.nstr(G2r(1, 10), 6)))
print("C Q1r(i, 3) = %s; G2r(i, 4) = %s" % (mp.nstr(Q1r(I, 3), 6), mp.nstr(G2r(I, 4), 6)))
print("C lim m Qr(i, m) = (-u^2 - 5u - 7)/(4u) at u = i: %s; 1e8 Qr(i, 1e8) = %s" % (
    mp.nstr((-I ** 2 - 5 * I - 7) / (4 * I), 6), mp.nstr(mp.mpf(10) ** 8 * Qr(I, mp.mpf(10) ** 8), 6)))
w = mp.mpf(189) / 50
print("C |D2(3.78 i, 802)| = %s; 3.78^2 802^12 DLX = %s; 3.78^2 802^13 DLX = %s" % (
    mp.nstr(abs(D2(I * w, 802)), 8), mp.nstr(w ** 2 * 802 ** 12 * DLX, 8), mp.nstr(w ** 2 * 802 ** 13 * DLX, 8)))
print("C 802^2 |G2(3.78, 802)| = %s against 1/(40 802) = %s" % (
    mp.nstr(802 ** 2 * abs(G2r(I * w, 802)) / 8, 6), mp.nstr(mp.mpf(1) / (40 * 802), 4)))
print("C |Q1(3.78, 801)| = %s, |Q1(w_inf, 801)| = %s" % (
    mp.nstr(abs(Q1r(I * w, 801)) / 8, 6), mp.nstr(abs(Q1r(I * OMI, 801)) / 8, 6)))
print("C |row0(3.87 i)| / 16384 = %s" % mp.nstr(abs((I * mp.mpf("3.87")) ** 2 + 5 * I * mp.mpf("3.87") + 7), 8))

# ---- F and the digamma series
Nj = lambda w, j: (-8 * (w ** 2 + 2 * I * w - 7) * j ** 3 - 4 * I * (w ** 3 + 6 * I * w ** 2 - 21 * w - 15 * I) * j ** 2
                   + 2 * I * (6 * w ** 3 + 19 * I * w ** 2 - 28 * w - 2 * I) * j - w * (w + I) * (w + 2 * I) * (2 * w + 3 * I))
Dj = lambda w, j: 2 * (-2 * I * j + w) * (-2 * I * j + w - 2 * I) * (-2 * I * j + w - I) * (-2 * I * j + w + I) * (
    -2 * I * j + w + 2 * I)
print("F Nj(0, 2) = %s, Dj(0, 2) = %s, F(0, 2) = %s; i(14j - 1)/(16(j + 1)(j^2 - 1/4)) at 2: %s" % (
    Nj(0, 2), Dj(0, 2), Nj(0, 2) / Dj(0, 2), I * 27 / (16 * 3 * mp.mpf("3.75"))))
print("F sum_{j>=2} F(0, j) = %s" % mp.nstr(mp.nsum(lambda j: Nj(0, j) / Dj(0, j), [2, mp.inf]), 8))
NFx = lambda w, x: (-8 * (w ** 2 + 2 * I * w - 7) - 4 * I * (w ** 3 + 6 * I * w ** 2 - 21 * w - 15 * I) * x
                    + 2 * I * (6 * w ** 3 + 19 * I * w ** 2 - 28 * w - 2 * I) * x ** 2
                    - w * (w + I) * (w + 2 * I) * (2 * w + 3 * I) * x ** 3)
NGx = lambda w, x: (8 * (w ** 2 - 5 * I * w - 7) - 4 * (w - I) * (4 * w - 15 * I) * x + 2 * (7 * w ** 2 - 12 * I * w - 2)
                    * x ** 2 - 3 * I * w * (w - 2 * I) * (w - I) * x ** 3)
print("F NFx(0, 1/2) = %s; C NGx(0, 1/2) = %s" % (NFx(0, mp.mpf(1) / 2), NGx(0, mp.mpf(1) / 2)))
print("D psi(2) = %s, ln 2 = %s; term(3, 9) = %s against 4/1000" % (
    mp.digamma(2), mp.log(2), 1 / mp.mpf(10) - 1 / mp.mpf(12)))
print("C |Q1(0.7, 3)| = %s, so the sbp2_tail break is false at w = 0.7, J = 2" % mp.nstr(abs(Q1r(I * mp.mpf("0.7"), 3)) / 8, 6))
print("B Bx(0, ..., 0) = gam(0) (1 + 0) invk(0, 1) / 2 = %s" % (gam(0) * invk(0, 1) / 2))
print("C NGu(0, 2) = %s, DGu(0, 2) = %s; ph(i, 0) = %s, ph(-i, 0) = %s" % (
    NGu(0, 2), DGu(0, 2), mp.nstr(ph(I, 0), 6), mp.nstr(ph(-I, 0), 6)))
print("B Bx(0,...,0) = BHi(0,...,0) = 3/8; IX(1/10, 1) = %s; t1 t3 = %s, t2^2 = %s" % (
    1 / (1 - mp.mpf(1) / 20), t(0, 1) * t(0, 3), t(0, 2) ** 2))
