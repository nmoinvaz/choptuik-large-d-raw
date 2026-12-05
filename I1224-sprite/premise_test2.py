#!/usr/bin/env python3
"""Premise tests P3b, P2b, P4 (REPORT.md 0.3a). python3 premise_test2.py DATADIR"""
import sys, math
exec(open('/home/sprite/out1224/premise_test.py').read().split('# ---------------- P1')[0])
# ----- P3b: qd rows, shift by -dDelta
qd = rd('delta_qd.csv'); Dstr = [r['D'] for r in qd]; Dex = [Fraction(Decimal(s)) for s in Dstr]
order = sorted(range(len(qd)), key=lambda i: Dex[i])
y = [mpf_of(total_parts(qd[i], ['Delta_q0','Delta_q1','Delta_q2','Delta_q3'])) for i in order]
xX = [mpf_of(Dex[i]) for i in order]; xF = [mp.mpf(float(Dstr[i])) for i in order]
dd = [slope(Dex[i]) * float(Fraction(float(Dstr[i])) - Dex[i]) for i in order]
big = [j for j, d in enumerate(dd) if abs(d) >= 1e-17]
ym = [y[j] - mp.mpf(dd[j]) for j in range(len(y))]
ok = True
print("P3b qd, Delta - dDelta (X-true by construction): rms over big rows")
for k in range(10, 15):
    rX = cheb_fit(xX, ym, k); rF = cheb_fit(xF, ym, k)
    a, b = rms([rX[j] for j in big]), rms([rF[j] for j in big]); ok &= a <= 0.1 * b
    print(f"  k {k}: X {a:.2e}  F {b:.2e}  X/F {a/b:.3f}")
print("P3b", "PASS" if ok else "FAIL")
# ----- P2b: dd rows
rows = [r for r in rd('delta_dd.csv') if not r['run'].startswith('lowD') and 45 <= float(r['D']) <= 60.1]
rows.sort(key=lambda r: Fraction(Decimal(r['D'])))
Dx = [Fraction(Decimal(r['D'])) for r in rows]; Df = [Fraction(float(r['D'])) for r in rows]
Y = [mpf_of(total_parts(r, ['Delta_hi', 'Delta_lo'])) for r in rows]
dds = [slope(Dx[i]) * float(Df[i] - Dx[i]) for i in range(len(rows))]
xsX = [mpf_of(d) for d in Dx]; xsF = [mpf_of(d) for d in Df]
def loo(xs, ys, i, deg=4, nn=8):
    idx = sorted((j for j in range(len(xs)) if j != i), key=lambda j: abs(xs[j] - xs[i]))[:nn]
    x0 = xs[i]
    X = mp.matrix([[(xs[j] - x0) ** p for p in range(deg + 1)] for j in idx]); yy = mp.matrix([ys[j] for j in idx])
    return mp.qr_solve(X, yy)[0][0] - ys[i]
sel = [i for i in range(len(rows)) if abs(dds[i]) >= 1e-17]
eX = {i: float(loo(xsX, Y, i)) for i in sel}; eF = {i: float(loo(xsF, Y, i)) for i in sel}
use = [i for i in sel if abs(eX[i]) < 1e-15 and abs(eF[i]) < 1e-15]
d = sorted(abs(eF[i]) - abs(eX[i]) for i in use)
neg = sum(v < 0 for v in d); pos = sum(v > 0 for v in d); n = neg + pos
from math import comb
p = sum(comb(n, k) for k in range(0, min(neg, pos) + 1)) * 2 / 2 ** n
print(f"\nP2b dd rows D 45-60.1: {len(sel)} rows with |dDelta| >= 1e-17, {len(use)} with both |e| < 1e-15")
print(f"  median |e_X| {sorted(abs(eX[i]) for i in use)[len(use)//2]:.2e}  median |e_F| {sorted(abs(eF[i]) for i in use)[len(use)//2]:.2e}"
      f"  median(|e_F|-|e_X|) {d[len(d)//2]:+.2e}  F better in {neg}, X better in {pos}, two-sided sign test p {min(p,1):.3f}")
print("P2b", "F-true" if (d[len(d)//2] < 0 and p <= 0.05) else ("X-true" if (d[len(d)//2] > 0 and p <= 0.05) else "UNDECIDED"))
# control: Delta - dDelta (X-true) and Delta + dDelta variants for dd
Yc = [Y[i] - mp.mpf(dds[i]) for i in range(len(rows))]
cX = {i: float(loo(xsX, Yc, i)) for i in sel}; cF = {i: float(loo(xsF, Yc, i)) for i in sel}
use2 = [i for i in sel if abs(cX[i]) < 1e-15 and abs(cF[i]) < 1e-15]
d2 = sorted(abs(cF[i]) - abs(cX[i]) for i in use2); neg2 = sum(v < 0 for v in d2); pos2 = sum(v > 0 for v in d2)
print(f"  control (Delta - dDelta, X-true by construction): F better in {neg2}, X better in {pos2}, median {d2[len(d2)//2]:+.2e}")
# ----- P4: direct rows D >= 250
A = rd('delta_all.csv')
dr = [r for r in A if r['kind'] == 'direct' and float(r['D']) >= 250]
print(f"\nP4 direct rows D >= 250: {len(dr)} rows; err range {min(float(r['err']) for r in dr):.1e} .. {max(float(r['err']) for r in dr):.1e}")
Dxs = [Fraction(Decimal(r['D'])) for r in dr]; Yd = [mp.mpf(r['Delta']) for r in dr]
wd = [1 / mp.mpf(r['err']) for r in dr]
def wls_chi2(xs, ys, w, K):
    ts = [1 / x for x in xs]; a, b = min(ts), max(ts)
    def rowf(t):
        u = (2 * t - (a + b)) / (b - a); T = [mp.mpf(1), u]
        for _ in range(K - 1): T.append(2 * u * T[-1] - T[-2])
        return T[:K + 1]
    X = mp.matrix([[w[i] * v for v in rowf(ts[i])] for i in range(len(xs))]); yy = mp.matrix([w[i] * ys[i] for i in range(len(xs))])
    c, _ = mp.qr_solve(X, yy)
    res = [sum(X[i, j] * c[j] for j in range(K + 1)) - yy[i] for i in range(len(xs))]
    return float(sum(r * r for r in res)) / (len(xs) - K - 1)
ok4x = ok4f = True
for K in range(12, 20):
    if len(dr) - K - 1 <= 0: break
    cx = wls_chi2([mpf_of(d) for d in Dxs], Yd, wd, K); cf = wls_chi2([mp.mpf(float(r['D'])) for r in dr], Yd, wd, K)
    ok4x &= cx <= 0.5 * cf and cx <= 4; ok4f &= cf <= 0.5 * cx and cf <= 4
    print(f"  K {K}: chi2/dof X {cx:10.3g}   F {cf:10.3g}")
print("P4", "X-true" if ok4x else ("F-true" if ok4f else "UNDECIDED"))
