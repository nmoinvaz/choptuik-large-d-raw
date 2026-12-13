"""Exact check of form S's rewritten centre series (centre_series_s) and u-series horizon (horizon_series_s) against
their current forms, in rationals: one lane, one point, the solves, d/dtau and 1/k fixed linear stand-ins. PASS when
every series of each pair is equal to its order; the control plants an error in each new loop (the centre's
(k - 1) cp as k cp; the horizon's sigma (p^2 + m^2)_(kk-1) with its sign flipped) and must break both matches.

    python3 fs_identity.py
"""
import random
import sys
from fractions import Fraction as F

rnd = random.Random(11)


def r():
    return F(rnd.randint(-9, 9) or 1, rnd.randint(1, 9))


KC, KS = 12, 12
sig, isig = F(1, 2), F(2)
n = r() + 5
n1, nh = n - 1, n / 2
DT, S1, S2, P0, P1, M0, C0, PP1 = r(), r(), r(), r(), r(), r(), r(), r()


def dtau(x):
    return DT * x


def ssolve(kap, rhs):
    return S1 * rhs + S2 * kap


def psolve(k, kappa, rhs):
    return rhs * P1 / (kappa + P0 + k)


def cs(x, y, k, lo=0, hi=None):
    hi = k if hi is None else hi
    return sum((x[i] * y[k - i] for i in range(lo, hi + 1)), F(0))


def csw(x, y, k, lo, hi, w):
    return sum((w(i) * x[i] * y[k - i] for i in range(lo, hi + 1)), F(0))


def inv_at(bb, ia, k):
    return -cs(bb, ia, k, 1, k) / bb[0]


def centre(new, plant=False):
    L = KC + 2
    pp, mm, cc, bb, ia, q, dmx, p2, m2 = ([F(0)] * L for _ in range(9))
    bb[0] = ia[0] = F(1)
    cc[0] = C0
    pp[1] = PP1 * sig
    mm[1] = -pp[1]
    p2[2], m2[2] = cs(pp, pp, 2), cs(mm, mm, 2)
    invc = 1 / cc[0]
    kap = -n1
    for k in range(2, KC + 1):
        dp, dm = dtau(pp[k - 1]) * sig, dtau(mm[k - 1]) * sig
        if new:
            cp, cm = cs(cc, pp, k, 1, k - 1), cs(cc, mm, k, 1, k - 1)
            xpx, xmx = pp[k - 1] * (k - 1) * sig, mm[k - 1] * (k - 1) * sig
            cpm = cp + cm
            r3 = ((dp + xpx) - cp * (k if plant else k - 1)) - cpm * nh
            r4 = ((dm + xmx) + cm * (k - 1)) + cpm * nh
        else:
            s1p = csw(cc, pp, k, 1, k - 1, lambda i: k - i)
            s1m = csw(cc, mm, k, 1, k - 1, lambda i: k - i)
            xpx = pp[k - 1] * (k - 1) * sig - s1p
            xmx = mm[k - 1] * (k - 1) * sig + s1m
            xcxp = csw(cc, pp, k, 1, k, lambda j: j)
            xcxm = csw(cc, mm, k, 1, k, lambda j: j)
            cp, cm = cs(cc, pp, k), cs(cc, mm, k)
            cpm = cp + cm
            r3 = (((dp + xpx) - xcxp) + cp) - cpm * nh
            r4 = (((dm + xmx) + xcxm) - cm) + cpm * nh
        mu11, mu12, mu21, mu22 = (1 - k) - nh, -nh, nh, (k - 1) + nh
        idel = 1 / (-((k - 1) * (k - 1 + n)))
        pp[k] = ((r4 * mu12 - r3 * mu22) * invc) * idel
        mm[k] = ((r3 * mu21 - r4 * mu11) * invc) * idel
        if new:
            p2[k + 1], m2[k + 1] = cs(pp, pp, k + 1), cs(mm, mm, k + 1)
            dmx[k] = (p2[k + 1] - m2[k + 1]) * isig
            q2k = p2[k] + m2[k]
        else:
            dmx[k] = (cs(pp, pp, k + 1) - cs(mm, mm, k + 1)) * isig
            q2k = cs(pp, pp, k) + cs(mm, mm, k)
        q[k] = q2k - cs(cc, dmx, k)
        bb[k] = ssolve(kap, cs(q, bb, k, 1, k))
        ia[k] = inv_at(bb, ia, k)
        cc[k] = cs(cc, ia, k, 0, k - 1) * n1 / k
    return dict(p=pp[:KC + 1], m=mm[:KC + 1], c=cc[:KC + 1])


def horizon(new, plant=False):
    L = KS + 2
    pp, mm, cc, bb, ia, qs, p2, m2, dp, dm, pm, pd, vv, vs, vd, ww, zc, dq, wr, zr = ([F(0)] * L for _ in range(20))
    one, sone = F(1), sig
    wfun = lambda c, i: one - c[0] if i == 0 else (-c[1] - sone if i == 1 else -c[i])
    zfun = lambda c, i: c[0] + one if i == 0 else (c[1] - sone if i == 1 else c[i])
    cc[0] = one
    mm[0] = M0
    m2[0] = mm[0] * mm[0]
    dm[0] = dtau(mm[0])
    ww[0], zc[0] = wfun(cc, 0), zfun(cc, 0)
    izc0 = one / zc[0]
    kap = F(0)
    for kk in range(KS + 1):
        if new:
            dq[kk] = m2[kk] - p2[kk]
            s = (p2[kk] + m2[kk]) + cs(cc, dq, kk)
            if kk > 0:
                s = s + (1 if plant else -1) * (p2[kk - 1] + m2[kk - 1]) * sig
        else:
            wr[kk], zr[kk] = wfun(cc, kk), zfun(cc, kk)
            s = cs(wr, p2, kk) + cs(zr, m2, kk)
        qs[kk] = s + qs[kk - 1] * sig if kk > 0 else s
        if kk == 0:
            kap = -qs[0] - n1
            bb[0] = ssolve(kap, -n1)
        else:
            bb[kk] = ssolve(kap, cs(qs, bb, kk, 1, kk))
        ia[kk] = inv_at(bb, ia, kk) if kk > 0 else 1 / bb[0]
        ca1 = cs(cc, ia, kk) - cc[kk]
        cc[kk + 1] = (cc[kk] * kk - ca1 * n1) / (kk + 1) * sig
        ww[kk + 1] = wfun(cc, kk + 1) - wfun(cc, kk) * sig
        vv[kk] = cc[kk + 1] * (kk + 1) * isig - cc[kk] * kk
        zc[kk + 1] = zfun(cc, kk + 1) - zfun(cc, kk) * sig
        pm[kk] = pp[kk] + mm[kk]
        wpu = csw(pp, ww, kk + 1, 0, kk, lambda i: i) * isig
        tau = -dp[kk - 1] * sig if kk >= 1 else F(0)
        if new:
            pd[kk] = pp[kk] - mm[kk]
            vs[kk], vd[kk] = vv[kk] + cc[kk], vv[kk] - cc[kk] * n1
            sm, dd = cs(vs, pd, kk), cs(vd, pm, kk)
            rs, ms = (sm + dd) / 2, (sm - dd) / 2
            rr = (tau - wpu) + rs
        else:
            rr = (((tau - wpu) + cs(vv, pp, kk)) + cs(cc, pp, kk)) - cs(cc, pm, kk) * nh
        c1 = cc[1] * isig
        kappa = ((c1 + one) * kk + c1 + one) - nh
        pp[kk] = psolve(kk, kappa, -rr)
        dp[kk] = dtau(pp[kk])
        p2[kk] = cs(pp, pp, kk)
        pm[kk] = pp[kk] + mm[kk]
        pd[kk] = pp[kk] - mm[kk]
        dq[kk] = m2[kk] - p2[kk]
        if kk == KS:
            break
        tau = dm[kk] - dm[kk - 1] * sig if kk >= 1 else dm[kk]
        zmu = csw(mm, zc, kk + 1, 0, kk, lambda i: i) * isig
        if new:
            rest = ((tau - zmu) + ms) + pp[kk] * nh
        else:
            rest = (((tau - zmu) - cs(vv, mm, kk)) - cs(cc, mm, kk)) + cs(cc, pm, kk) * nh
        mm[kk + 1] = rest * izc0 / (kk + 1) * sig
        dm[kk + 1] = dtau(mm[kk + 1])
        m2[kk + 1] = cs(mm, mm, kk + 1)
    return dict(p=pp[:KS + 1], m=mm[:KS + 1], c=cc[:KS + 1])


def report(name, a, b, bp):
    same = all(a[s] == b[s] for s in a)
    fired = [s for s in a if a[s] != bp[s]]
    for s in a:
        first = next((k for k, (x, y) in enumerate(zip(a[s], b[s])) if x != y), None)
        print(f"{name} {s}: {'equal' if first is None else f'differs from order {first}'} to order {len(a[s]) - 1}")
    print(f"{name} control: {'fires' if fired else 'SILENT'} ({', '.join(fired)})")
    return same and bool(fired)


ok = report("centre", centre(False), centre(True), centre(True, True))
ok = report("horizon", horizon(False), horizon(True), horizon(True, True)) and ok
print("PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
