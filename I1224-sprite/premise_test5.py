import sys
exec(open('/home/sprite/out1224/premise_test3.py').read().split('rows = [r for r in rd')[0])
from math import comb
import re
A = rd('delta_all.csv')
rows = [r for r in A if r['kind'] == 'pinned']
# one row per D (distinct decimals), sorted
seen = {}
for r in rows: seen.setdefault(Fraction(Decimal(r['D'])), r)
Dx = sorted(seen); rows = [seen[d] for d in Dx]
print(f"pinned rows: {len(rows)} distinct D, {float(Dx[0]):.4f}..{float(Dx[-1]):.4f}")
Df = [Fraction(float(r['D'])) for r in rows]
Y = [mpf_of(total_parts(r, ['Delta_q0', 'Delta_q1', 'Delta_q2', 'Delta_q3'])) for r in rows]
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
    p = min(1.0, 2 * sum(comb(n, k) for k in range(0, min(neg, pos) + 1)) / 2 ** n) if n else 1
    verdict = ("X-true" if (sf - sx > 0 and p <= 0.01 and len(use) >= 60) else "F-true" if (sx - sf > 0 and p <= 0.01 and len(use) >= 60) else "UNDECIDED")
    print(f"{label}: |dDelta|>=3e-18 rows {len(sel)}, used {len(use)}; sum e_X^2 {sx:.3e}  sum e_F^2 {sf:.3e}; F closer {neg}, X closer {pos}; p {p:.4f} -> {verdict}")
run(Y, "pinned real")
run([Y[i] - mp.mpf(dds[i]) for i in range(len(rows))], "pinned control Delta - dDelta (must be X-true)")
run([Y[i] + mp.mpf(dds[i]) for i in range(len(rows))], "pinned control Delta + dDelta (must be F-true)")
