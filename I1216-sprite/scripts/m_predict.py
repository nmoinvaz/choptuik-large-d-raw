#!/usr/bin/env python3
"""R4 predictions at D 3.030 / 3.020 / 3.010 and the empirical e(320; D) trend.  python -I m_predict.py"""
import csv, json, numpy as np
from scipy.optimize import least_squares
OUT = '/home/sprite/out1216'
par = json.load(open(f'{OUT}/m_fit_params.json')); a0, b0 = par['a'], par['b']
sf = list(csv.DictReader(open(f'{OUT}/m_model_sfixed.csv')))
t320 = sorted([(float(r['D']), float(r['s_fixed'])) for r in sf if r['tilted'] == '1' and r['M'] == '320'])
D = np.array([t[0] for t in t320]); s = np.array([t[1] for t in t320])
print('tilted M 320 s_fixed:', [(d, round(v, 5)) for d, v in t320])
# s(D) extrapolation models (spread over fit choices)
lin = np.polyfit(D, s, 1); quad = np.polyfit(D, s, 2)
pw = np.polyfit(np.log(D - 3.0), np.log(s), 1)
models = {'linear': lambda d: np.polyval(lin, d), 'quadratic': lambda d: np.polyval(quad, d), 'power eps^q': lambda d: np.exp(np.polyval(pw, np.log(d - 3.0)))}
print('power exponent q =', pw[0], ' linear zero at D =', -lin[1]/lin[0])
for k, f in models.items(): print(f'  s({k}): ' + ', '.join(f'{d}: {float(f(d)):.4f}' for d in (3.030, 3.020, 3.010)))
# descriptive refit including the tilted pairs (a, b)
lad = list(csv.DictReader(open(f'{OUT}/m_fit_holdout.csv')))
pairs = [(float(r['D']), int(r['M1']), int(r['M2']), float(r['obs']), r['src']) for r in lad if r['model'] == 'model']
sD = {}
for r in sf:
    if r['tilted'] == '0': sD.setdefault(round(float(r['D']), 6), []).append(float(r['s_fixed']))
sD = {k: np.mean(v) for k, v in sD.items()}
sT = {round(float(r['D']), 6): float(r['s_fixed']) for r in sf if r['tilted'] == '1' and r['M'] == '384'}
def sfor(Dv, src): return sD[round(Dv, 6)] if src == 'x' else sT[round(Dv, 6)]
def dm(a, b, s_, M1, M2): return np.exp(a - b*s_*M1) - np.exp(a - b*s_*M2)
def res(p, rows): return [np.log(dm(p[0], p[1], sfor(r[0], r[4]), r[1], r[2])) - np.log(r[3]) for r in rows]
ref = least_squares(res, [a0, b0], args=(pairs,)); a1, b1 = ref.x
print('refit on all 15 pairs: a, b =', a1, b1, ' log residuals', np.round(res(ref.x, pairs), 2))
# empirical exponential-in-D trend of d(320->384)
emp = [(3.05, 2.097e-11), (3.0475, 3.7710620666428304e-11), (3.04375, 8.814034341042314e-11), (3.04315, 1.0079e-10), (3.043, 1.042e-10), (3.0425, 1.164e-10)]
Dd = np.array([e[0] for e in emp]); ld = np.log([e[1] for e in emp]); sl = np.polyfit(Dd, ld, 1)
print('empirical d(320->384) = exp(%.3f + %.1f (3.0425 - D))...' % (0, -sl[0]), ' rate per unit D', -sl[0])
rows = []
for D_t in (3.030, 3.020, 3.010):
    e_emp = float(np.exp(np.polyval(sl, D_t)))
    # the pair d(320->384) ~ e(320) (1 - r), r = e(384)/e(320) is below 1e-2 here
    rows.append(dict(D=D_t, source='empirical exp-in-D of d(320->384)', M=320, e=e_emp))
    for k, f in models.items():
        st = float(f(D_t))
        for lab, (aa, bb) in (('R4 as pre-registered (x-chart fit)', (a0, b0)), ('R4 refit on all pairs', (a1, b1))):
            for M in (192, 256, 288, 320, 352, 384):
                rows.append(dict(D=D_t, source=f'{lab}; s {k}', M=M, e=float(np.exp(aa - bb*st*M))))
with open(f'{OUT}/m_predictions.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=['D', 'source', 'M', 'e']); w.writeheader(); w.writerows(rows)
print('\ne(M) at D 3.010 (error of Delta(M) against the converged value):')
for r in rows:
    if r['D'] == 3.010 and r['M'] in (256, 320, 384) or (r['D'] == 3.010 and r['source'].startswith('empirical')):
        print(f"  {r['source']:55s} M {r['M']}: {r['e']:.2e}")
# M needed for 1e-6 and 1e-7
print('\nM needed so that e <= 1e-6 (1e-7) at D 3.010')
for lab, (aa, bb) in (('R4 pre-registered', (a0, b0)), ('R4 refit', (a1, b1))):
    for k, f in models.items():
        st = float(f(3.010))
        for tgt in (1e-6, 1e-7):
            M = (aa - np.log(tgt))/(bb*st)
            print(f'  {lab:18s} s {k:12s} target {tgt:.0e}: M = {M:.0f}')
