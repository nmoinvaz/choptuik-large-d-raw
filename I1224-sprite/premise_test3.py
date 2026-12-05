import sys
exec(open('/home/sprite/out1224/premise_test2.py').read().split('# ----- P3b')[0])
from math import comb
rows = [r for r in rd('delta_dd.csv') if not r['run'].startswith('lowD') and 45 <= float(r['D']) <= 60.1]
rows.sort(key=lambda r: Fraction(Decimal(r['D'])))
Dx = [Fraction(Decimal(r['D'])) for r in rows]; Df = [Fraction(float(r['D'])) for r in rows]
Y = [mpf_of(total_parts(r, ['Delta_hi', 'Delta_lo'])) for r in rows]
dds = [slope(Dx[i]) * float(Df[i] - Dx[i]) for i in range(len(rows))]
xsX = [mpf_of(d) for d in Dx]; xsF = [mpf_of(d) for d in Df]
def loo(xs, ys, i, deg=4, nn=10):
    idx = sorted((j for j in range(len(xs)) if j != i), key=lambda j: abs(xs[j] - xs[i]))[:nn]
    x0 = xs[i]
    X = mp.matrix([[(xs[j] - x0) ** p for p in range(deg + 1)] for j in idx]); yy = mp.matrix([ys[j] for j in idx])
    return mp.qr_solve(X, yy)[0][0] - ys[i]
def run(Yv, label):
    sel = [i for i in range(len(rows)) if abs(dds[i]) >= 3e-18]
    eX = {i: float(loo(xsX, Yv, i)) for i in sel}; eF = {i: float(loo(xsF, Yv, i)) for i in sel}
    use = [i for i in sel if abs(eX[i]) < 1e-16 and abs(eF[i]) < 1e-16]
    sx = sum(eX[i]**2 for i in use); sf = sum(eF[i]**2 for i in use)
    neg = sum(abs(eF[i]) < abs(eX[i]) for i in use); pos = sum(abs(eF[i]) > abs(eX[i]) for i in use); n = neg + pos
    p = min(1.0, 2 * sum(comb(n, k) for k in range(0, min(neg, pos) + 1)) / 2 ** n)
    verdict = ("X-true" if (sf - sx > 0 and p <= 0.01 and len(use) >= 60) else "F-true" if (sx - sf > 0 and p <= 0.01 and len(use) >= 60) else "UNDECIDED")
    print(f"{label}: rows with |dDelta|>=3e-18 {len(sel)}, used {len(use)}; sum e_X^2 {sx:.3e}  sum e_F^2 {sf:.3e}; F closer in {neg}, X closer in {pos}; p {p:.4f} -> {verdict}")
    return use, eX, eF
use, eX, eF = run(Y, "P2c real")
run([Y[i] - mp.mpf(dds[i]) for i in range(len(rows))], "P2c control (Delta - dDelta)")
run([Y[i] + mp.mpf(dds[i]) for i in range(len(rows))], "control 2 (Delta + dDelta)")
# by run
from collections import defaultdict
by = defaultdict(lambda: [0, 0, 0])
for i in use:
    k = rows[i]['run']; by[k][0] += 1; by[k][1] += abs(eF[i]) < abs(eX[i]); by[k][2] += abs(eF[i]) > abs(eX[i])
print("by run (rows used, F closer, X closer):", dict(by))
