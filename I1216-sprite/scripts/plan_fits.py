#!/usr/bin/env python3
"""R1 (plan steps vs margin), R2 (call time), R3 (start residual).  python -I plan_fits.py"""
import csv, json, sys
import numpy as np
from scipy.optimize import least_squares

OUT = '/home/sprite/out1216'
out = {}

# ---------------- R1 -----------------
r1_fit_320 = [(1.065e-3, 841, 3.0425), (8.623e-4, 1002, 3.040), (7.568e-4, 1115, 3.03875), (4.241e-4, 1723, 3.035)]
r1_hold_320 = [(1.863e-4, 3081, 3.0325, 'A 1.45e-3'), (1.917e-4, 3036, 3.031, 'A 2.5e-3'), (9.185e-5, 4929, 3.030, 'A 2.5e-3, fail state')]
r1_fit_384 = [(1.102e-3, 906, 3.0425), (7.279e-4, 1288, 3.038), (5.489e-4, 1600, 3.036)]
r1_hold_384 = [(2.663e-4, 2772, 3.033, 'A 1.45e-3')]

def fit_pow(data):
    m = np.array([d[0] for d in data]); N = np.array([d[1] for d in data], float)
    A = np.vstack([np.ones(len(m)), np.log(m)]).T
    coef, *_ = np.linalg.lstsq(A, np.log(N), rcond=None)
    return coef[0], -coef[1]     # ln N* (at m=1), r  with N = exp(c0) m^-r
rows = []
for tag, fit, hold in (('M320', r1_fit_320, r1_hold_320), ('M384', r1_fit_384, r1_hold_384)):
    c0, r = fit_pow(fit)
    print(f'R1 {tag}: N = exp({c0:.3f}) * m^-{r:.3f}')
    for m, N, D, note in [(f[0], f[1], f[2], 'fit') for f in fit] + [(h[0], h[1], h[2], 'HOLD-OUT ' + h[3]) for h in hold]:
        pred = np.exp(c0) * m ** (-r)
        rows.append(dict(set=tag, D=D, margin=m, own_plan=N, pred=pred, ratio=pred/N, role=note))
        print(f'   D {D}: m {m:.3e} own {N} pred {pred:.0f} ratio {pred/N:.2f} {note}')
    # control: permute margins among fit states
    import itertools
    mm = [f[0] for f in fit]; NN = [f[1] for f in fit]
    worst = 0
    for perm in itertools.permutations(range(len(fit))):
        if list(perm) == list(range(len(fit))): continue
        fp = [(mm[perm[i]], NN[i], fit[i][2]) for i in range(len(fit))]
        c0p, rp = fit_pow(fp)
        errs = [abs(np.exp(c0p) * h[0] ** (-rp) / h[1] - 1) for h in hold]
        worst = max(worst, max(errs))
    print(f'   control (margins permuted, worst over permutations): max hold-out error {worst:.2f}')
    out[f'R1_{tag}'] = dict(lnNstar=c0, r=r, control_worst=worst)
with open(f'{OUT}/r1_plan_vs_margin.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

# ---------------- R2 -----------------
calls = list(csv.DictReader(open(f'{OUT}/calls.csv')))
states = {}
for r in calls:
    if r['it'] == '0': continue
    f = r['file'].split('/')[-1]
    if not r['t_jac']: continue
    key = (f, r['D'], r['M'], r['steps'])
    states.setdefault(key, []).append((float(r['t_jac']), float(r['load'])))
st = []
for (f, D, M, N), v in states.items():
    if f.startswith('cut1') or f.startswith('p5r_'):   # first-call-only records after a jump/cut; kept in the outlier list
        pass
    mach = 'macm3' if f.startswith('q384') else 'dh610'
    st.append(dict(file=f, D=float(D), M=int(M), N=int(N), t=np.mean([x[0] for x in v]), load=np.mean([x[1] for x in v]), n=len(v), mach=mach))
st.sort(key=lambda s: (s['mach'], s['M'], -s['D']))
for s in st: print(f"  {s['mach']} M {s['M']} D {s['D']:<8} N {s['N']:>5} t_jac {s['t']:7.0f} load {s['load']:5.1f} calls {s['n']}  {s['file'][:30]}")

def fit_t(rows, use_load=True):
    y = np.log([r['t'] for r in rows]); X = [np.ones(len(rows)), np.log([r['N'] for r in rows])]
    if use_load: X.append(np.array([r['load'] - 10 for r in rows]))
    X = np.vstack(X).T
    coef, *_ = np.linalg.lstsq(X, y, rcond=None)
    return coef
def pred_t(coef, r, use_load=True):
    v = coef[0] + coef[1] * np.log(r['N'])
    if use_load: v += coef[2] * (r['load'] - 10)
    return np.exp(v)
res2 = {}
for mach, M in (('dh610', 320), ('dh610', 384), ('macm3', 384)):
    rows = [s for s in st if s['mach'] == mach and s['M'] == M]
    nN = len(set(r['N'] for r in rows))
    print(f'R2 {mach} M {M}: {len(rows)} states, {nN} distinct N')
    for use_load in (True, False):
        if nN < 3 and use_load: continue
        # leave one state out
        errs = []
        for i in range(len(rows)):
            tr = rows[:i] + rows[i+1:]
            if len(set(r['N'] for r in tr)) < 2: errs.append(None); continue
            c = fit_t(tr, use_load)
            errs.append(pred_t(c, rows[i], use_load) / rows[i]['t'] - 1)
        c = fit_t(rows, use_load)
        print(f'   use_load={use_load} coef ln s {c[0]:.3f} gamma {c[1]:.3f}' + (f' delta {c[2]:.4f}' if use_load else '') + '  LOO rel err: ' + ' '.join('--' if e is None else f'{e:+.2f}' for e in errs))
        res2[f'{mach}_{M}_load{int(use_load)}'] = dict(coef=[float(x) for x in c], loo=[None if e is None else float(e) for e in errs], files=[r['file'] for r in rows])
json.dump(res2, open(f'{OUT}/r2_fits.json', 'w'), indent=1)
