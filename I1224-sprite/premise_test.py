#!/usr/bin/env python3
"""Step P: is Delta the value at the exact decimal of D (X) or at its double (F)?  See REPORT.md 0.3 for the pass rules.
python3 premise_test.py DATADIR"""
import sys, csv, os, re
from fractions import Fraction
from decimal import Decimal
import mpmath as mp
mp.mp.dps = 60
DATA = sys.argv[1]
sys.argv = [sys.argv[0], DATA]
exec(open('/home/sprite/out1224/row_sensitivity.py').read().split('if __name__')[0])   # slope(), rd(), pts

def total_parts(r, names):
    return sum((Fraction(float(r[n])) for n in names if r[n] not in ("", None)), Fraction(0))

def mpf_of(fr): return mp.mpf(fr.numerator) / fr.denominator

def cheb_fit(xs, ys, k):
    a, b = min(xs), max(xs)
    def rowf(x):
        u = (2 * x - (a + b)) / (b - a); T = [mp.mpf(1), u]
        for _ in range(k - 1): T.append(2 * u * T[-1] - T[-2])
        return T[:k + 1]
    X = mp.matrix([rowf(x) for x in xs]); y = mp.matrix(ys)
    c = mp.qr_solve(X, y)[0]
    res = [sum(X[i, j] * c[j] for j in range(k + 1)) - ys[i] for i in range(len(xs))]
    return res

def rms(v): return float(mp.sqrt(sum(x * x for x in v) / len(v))) if v else float('nan')

# ---------------- P1: qd rows
qd = rd('delta_qd.csv')
Dstr = [r['D'] for r in qd]
Dex = [Fraction(Decimal(s)) for s in Dstr]
# drop rows with a neighbour within 1e-4 in D (algfit amendment 1: the table's D is rounded for those)
order = sorted(range(len(qd)), key=lambda i: Dex[i])
near = set()
for a, b in zip(order, order[1:]):
    if abs(Dex[a] - Dex[b]) < Fraction(1, 10000): near.update((a, b))
keep = [i for i in order if i not in near]
print(f"qd rows {len(qd)}, rows within 1e-4 of another row's D (dropped, algfit amendment 1): {len(near)} -> {sorted(float(Dex[i]) for i in near)}")
y = [mpf_of(total_parts(qd[i], ['Delta_q0', 'Delta_q1', 'Delta_q2', 'Delta_q3'])) for i in keep]
xX = [mpf_of(Dex[i]) for i in keep]
xF = [mp.mpf(float(Dstr[i])) for i in keep]
dd = [slope(Dex[i]) * float(Fraction(float(Dstr[i])) - Dex[i]) for i in keep]
big = [j for j, d in enumerate(dd) if abs(d) >= 1e-17]
print(f"qd rows kept {len(keep)}, rows with |dDelta| >= 1e-17: {len(big)}, max |dDelta| {max(abs(d) for d in dd):.2e}")
print(f"{'k':>3}{'rms X (all)':>13}{'rms F (all)':>13}{'rms X (big)':>13}{'rms F (big)':>13}{'F/X':>9}   | control (Delta + dDelta): rms X, rms F, X/F")
p1_ok = True
for k in range(6, 15):
    rX = cheb_fit(xX, y, k); rF = cheb_fit(xF, y, k)
    yc = [y[j] + mp.mpf(dd[j]) for j in range(len(y))]
    cX = cheb_fit(xX, yc, k); cF = cheb_fit(xF, yc, k)
    sel = lambda r: [r[j] for j in big]
    line = (f"{k:>3}{rms(rX):>13.2e}{rms(rF):>13.2e}{rms(sel(rX)):>13.2e}{rms(sel(rF)):>13.2e}{rms(sel(rF))/max(rms(sel(rX)),1e-300):>9.1f}"
            f"   | {rms(sel(cX)):.2e} {rms(sel(cF)):.2e} {rms(sel(cX))/max(rms(sel(cF)),1e-300):.1f}")
    print(line)
    if 8 <= k <= 12:
        p1_ok &= rms(sel(rX)) <= 0.1 * rms(sel(rF)) and rms(sel(rF)) >= 3e-18
print("P1", "PASS" if p1_ok else "FAIL (not met)")

# ---------------- P2: dd rows D 45-60.1 (delta_dd.csv, continuation runs)
rows = [r for r in rd('delta_dd.csv') if not r['run'].startswith('lowD') and 45 <= float(r['D']) <= 60.1]
rows.sort(key=lambda r: Fraction(Decimal(r['D'])))
Dx = [Fraction(Decimal(r['D'])) for r in rows]
Df = [Fraction(float(r['D'])) for r in rows]
Y = [mpf_of(total_parts(r, ['Delta_hi', 'Delta_lo'])) for r in rows]
dds = [slope(Dx[i]) * float(Df[i] - Dx[i]) for i in range(len(rows))]
def loo(xs, ys, i, deg=4, nn=8):
    idx = sorted((j for j in range(len(xs)) if j != i), key=lambda j: abs(xs[j] - xs[i]))[:nn]
    x0 = xs[i]
    X = mp.matrix([[(xs[j] - x0) ** p for p in range(deg + 1)] for j in idx]); yy = mp.matrix([ys[j] for j in idx])
    c = mp.qr_solve(X, yy)[0]
    return c[0] - ys[i]
xsX = [mpf_of(d) for d in Dx]; xsF = [mpf_of(d) for d in Df]
sel = [i for i in range(len(rows)) if abs(dds[i]) >= 1e-17]
print(f"\ndd rows D 45-60.1: {len(rows)}, with |dDelta| >= 1e-17: {len(sel)}, max {max(abs(d) for d in dds):.2e}")
# exclude rows whose 8 neighbours are not within 0.5 in D (isolated)
good = [i for i in sel if sorted(abs(xsX[j] - xsX[i]) for j in range(len(rows)) if j != i)[7] < 0.5]
print(f"  of those with 8 neighbours within 0.5: {len(good)}")
eX = [loo(xsX, Y, i) for i in good]; eF = [loo(xsF, Y, i) for i in good]
Yc = [Y[i] + mp.mpf(dds[i]) for i in range(len(rows))]
cX = [loo(xsX, Yc, i) for i in good]; cF = [loo(xsF, Yc, i) for i in good]
print(f"  LOO rms: X {rms(eX):.2e}  F {rms(eF):.2e}  X/F {rms(eX)/rms(eF):.2f}   | control (Delta + dDelta): X {rms(cX):.2e}  F {rms(cF):.2e}  X/F {rms(cX)/rms(cF):.2f}")
p2 = len(good) >= 30 and rms(eX) <= 0.5 * rms(eF)
print("P2", "PASS (exact)" if p2 else ("FAIL: float better" if rms(eF) <= 0.5 * rms(eX) else "UNDECIDED"))
print("P3 control swaps verdict:", "PASS" if (rms(cF) <= 0.5 * rms(cX)) else "FAIL")
