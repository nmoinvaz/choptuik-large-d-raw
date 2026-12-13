"""Exact check of the rewritten Moebius horizon loop (form_s.rs horizon_mob) against its current form, in rationals.

Both loops are transcribed with one lane and one collocation point: every series coefficient is a Fraction, and the
solves, d/dtau and 1/k are fixed linear stand-ins that the rewrite does not touch. PASS when every series of the two
loops is equal to order KS; the control plants a sign error in one correction (V V's 2 v_0 p_k) and must break that.

    python3 mob_identity.py [--plant]
"""
import random
import sys
from fractions import Fraction as F

KS = 14
rnd = random.Random(7)


def r():
    return F(rnd.randint(-9, 9) or 1, rnd.randint(1, 9))


# stand-ins and constants shared by both loops
DT, S1, S2, P0, P1 = r(), r(), r(), r(), r()
n1, nh1, ts, io, two_h0, mts2, iq, rz, ap = r(), r(), r(), r(), r(), r(), r(), r(), r()
two_io, m2io = 2 * io, -2 * io
hh, hneg, eneg = [r(), r(), r()], [r(), r(), r()], [r(), r(), r()]
m0 = r()


def dtau(x):
    return DT * x


def ssolve(kap, rhs):
    return S1 * rhs + S2 * kap


def psolve(k, kappa, rhs):
    return rhs * P1 / (kappa + P0 + k)


def cs(x, y, k, lo, hi):
    return sum((x[i] * y[k - i] for i in range(lo, hi + 1)), F(0))


def zrec(w, zw, k):
    return w[0] if k == 0 else (w[k] - ts * w[k - 1]) - rz * zw[k - 1]


def old():
    L = KS + 3
    uu, vv, xx, gg, cc, q, du, dv, qn, vvc, uvc, hcm, hce, zvvc, zv = ([F(0)] * L for _ in range(15))
    cc[0] = F(1)
    qn[0] = 2 * m0
    kap = ib0 = F(0)
    for k in range(KS + 1):
        uu[k] = qn[k] / 2
        vv[k] = -uu[k]
        uvc[k] = cs(uu, vv, k, 0, k)
        s_vv = cs(vv, vv, k, 0, k)
        s_uu = cs(uu, uu, k, 0, k)
        s_cuv = cs(cc, uvc, k, 0, k)
        vvc[k] = s_vv
        zvv = zrec(vvc, zvvc, k)
        q[k] = (s_uu + zvv) / 2 - s_cuv
        if k == 0:
            kap = -q[0] - n1
            xx[0] = ssolve(kap, q[0] - DT)
            ib0 = 1 / (1 + xx[0])
        else:
            xx[k] = ssolve(kap, q[k] + cs(q, xx, k, 1, k))
        s_cx = cs(cc, xx, k, 0, k)
        s_gx = cs(gg, xx, k, 0, k - 1) if k >= 1 else F(0)
        gs = -n1 * s_cx - s_gx
        gg[k] = gs * ib0
        s = mts2 * gg[k]
        for i in range(1, min(k, 2) + 1):
            s -= hh[i] * cc[k - i + 1] * (k - i + 1)
        cc[k + 1] = s * (1 + ap) / (k + 1)
        hc = sum(hh[i] * cc[k - i] for i in range(min(k, 2) + 1))
        hcm[k] = hneg[k] + hc if k <= 2 else hc
        hce[k] = eneg[k] + hc if k <= 2 else hc
        if k >= 1:
            du[k - 1] = uu[k] * k
            dv[k - 1] = vv[k] * k
        s_hu = cs(hcm, du, k, 1, k) if k >= 1 else F(0)
        s_hv = cs(hce, dv, k, 1, k) if k >= 1 else F(0)
        s_gu, s_gv, s_cu = cs(gg, uu, k, 0, k), cs(gg, vv, k, 0, k), cs(cc, uu, k, 0, k)
        deriv = two_io * (s_hu + s_hv) if k >= 1 else F(0)
        zvk = zrec(vv, zv, k)
        rr = ((((deriv + dtau(uu[k] + zvk)) - s_gu) - s_gv) + zvk) - n1 * s_cu
        kappa = (io * (ts + two_h0 * cc[1])) * k - gg[0] - nh1
        pk = psolve(k, kappa, -rr) / 2
        uu[k] += pk
        vv[k] += pk
        if k >= 1:
            du[k - 1] = uu[k] * k
            dv[k - 1] = vv[k] * k
        du[k] = dv[k] = F(0)
        s_vv, s_uv, s_gv = cs(vv, vv, k, 0, k), cs(uu, vv, k, 0, k), cs(gg, vv, k, 0, k)
        s_cv = [cs(cc, dv, k - i, 0, k - i) for i in range(min(k, 2) + 1)]
        vvc[k], uvc[k] = s_vv, s_uv
        zvvc[k] = zrec(vvc, zvvc, k)
        zv[k] = zrec(vv, zv, k)
        ak = sum(hh[i] * (du[k - i] - s_cv[i]) for i in range(min(k, 2) + 1))
        ak = (m2io * ak + dtau(uu[k])) - s_gv
        qn[k + 1] = iq * ak / (k + 1)
    return dict(u=uu[:KS + 1], v=vv[:KS + 1], c=cc[:KS + 1], g=gg[:KS + 1], x=xx[:KS + 1], qn=qn[:KS + 2])


def new(plant):
    L = KS + 3
    uu, vv, xx, gg, cc, q, du, dv, qn, vvc, uvc, hc, ds, ww, zvvc, zv = ([F(0)] * L for _ in range(16))
    cc[0] = F(1)
    qn[0] = 2 * m0
    kap = ib0 = F(0)
    cv_prev = [F(0), F(0)]  # c V' at orders k - 1 and k - 2, from the order before
    for k in range(KS + 1):
        uu[k] = qn[k] / 2
        vv[k] = -uu[k]
        uvc[k] = cs(uu, vv, k, 0, k)
        s_vv = cs(vv, vv, k, 0, k)
        s_uu = cs(uu, uu, k, 0, k)
        s_cuv = cs(cc, uvc, k, 0, k)
        vvc[k] = s_vv
        zvv = zrec(vvc, zvvc, k)
        q[k] = (s_uu + zvv) / 2 - s_cuv
        if k == 0:
            kap = -q[0] - n1
            xx[0] = ssolve(kap, q[0] - DT)
            ib0 = 1 / (1 + xx[0])
        else:
            xx[k] = ssolve(kap, q[k] + cs(q, xx, k, 1, k))
        # w = (n - 1) c + G, its order k without G_k, which is formed from this sum
        ww[k] = n1 * cc[k]
        gg[k] = -cs(ww, xx, k, 0, k) * ib0
        ww[k] = n1 * cc[k] + gg[k]
        s = mts2 * gg[k]
        for i in range(1, min(k, 2) + 1):
            s -= hh[i] * cc[k - i + 1] * (k - i + 1)
        cc[k + 1] = s * (1 + ap) / (k + 1)
        hc[k] = sum(hh[i] * cc[k - i] for i in range(min(k, 2) + 1))
        if k >= 1:
            du[k - 1] = uu[k] * k
            dv[k - 1] = vv[k] * k
            ds[k - 1] = du[k - 1] + dv[k - 1]
        deriv = F(0)
        if k >= 1:
            s_hs = cs(hc, ds, k, 1, k)
            for i in range(1, min(k, 2) + 1):
                s_hs += hneg[i] * du[k - i] + eneg[i] * dv[k - i]
            deriv = two_io * s_hs
        s_wu, s_gv = cs(ww, uu, k, 0, k), cs(gg, vv, k, 0, k)
        zvk = zrec(vv, zv, k)
        rr = (((deriv + dtau(uu[k] + zvk)) - s_wu) - s_gv) + zvk
        kappa = (io * (ts + two_h0 * cc[1])) * k - gg[0] - nh1
        pk = psolve(k, kappa, -rr) / 2
        uu[k] += pk
        vv[k] += pk
        if k >= 1:
            du[k - 1] = uu[k] * k
            dv[k - 1] = vv[k] * k
            ds[k - 1] = du[k - 1] + dv[k - 1]
        du[k] = dv[k] = ds[k] = F(0)
        # V V, U V and G V change only in their terms with v_k and u_k, by p_k
        if k == 0:
            s_vv, s_uv = vv[0] * vv[0], uu[0] * vv[0]
        else:
            s_vv = s_vv + (-2 if plant else 2) * vv[0] * pk
            s_uv = uvc[k] + (uu[0] + vv[0]) * pk
        s_gv = s_gv + gg[0] * pk
        # c V' at k - 1 gains its term c_0 v'_(k-1), final now; at k - 2 it is the order before's, unchanged
        s_cv = [cs(cc, dv, k, 0, k), cv_prev[0] + cc[0] * dv[k - 1] if k >= 1 else F(0), cv_prev[1]]
        cv_prev = [s_cv[0], s_cv[1]]
        vvc[k], uvc[k] = s_vv, s_uv
        zvvc[k] = zrec(vvc, zvvc, k)
        zv[k] = zrec(vv, zv, k)
        ak = sum(hh[i] * (du[k - i] - s_cv[i]) for i in range(min(k, 2) + 1))
        ak = (m2io * ak + dtau(uu[k])) - s_gv
        qn[k + 1] = iq * ak / (k + 1)
    return dict(u=uu[:KS + 1], v=vv[:KS + 1], c=cc[:KS + 1], g=gg[:KS + 1], x=xx[:KS + 1], qn=qn[:KS + 2])


def main():
    a, b, bp = old(), new(False), new(True)
    same = all(a[n] == b[n] for n in a)
    differ = [n for n in a if a[n] != bp[n]]
    for n in a:
        first = next((k for k, (s, t) in enumerate(zip(a[n], b[n])) if s != t), None)
        print(f"{n:3}: {'equal' if first is None else f'differs from order {first}'} to order {len(a[n]) - 1}")
    print(f"control (V V's correction with its sign flipped): {'fires' if differ else 'SILENT'} ({', '.join(differ)})")
    ok = same and bool(differ)
    print("PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


main()
