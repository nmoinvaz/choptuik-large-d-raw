#!/usr/bin/env python3
"""R6: cost per 0.001 and totals.  python -I cost_model.py"""
import csv, json, numpy as np
OUT = '/home/sprite/out1216'
r1 = json.load(open(f'{OUT}/r2_fits.json'))
# R1 coefficients (printed by plan_fits.py): N = exp(c0) m^-r
R1 = {320: (1.442, 0.774), 384: (1.239, 0.818)}
def N_of_margin(m, M=320):
    c0, r = R1[M]; return np.exp(c0) * m ** (-r)
# R2 fits: M 320 on dh610
c320 = r1['dh610_320_load1']['coef']      # ln s, gamma, delta(load-10)
c320n = r1['dh610_320_load0']['coef']     # ln s, gamma
def t_call_320(N, load=10.0, how='load'):
    if how == 'load': return float(np.exp(c320[0] + c320[1]*np.log(N) + c320[2]*(load-10)))
    return float(np.exp(c320n[0] + c320n[1]*np.log(N)))
# M exponent from the three dh610 pairs (same-N-normalised): t/N^1.065
pairs = [(1360, 1409, 10.3, 2477, 1512, 9.4), (1429, 1409, 11.9, 3219, 1512, 14.4), (1786, 1409, 15.9, 3453, 1512, 15.5)]
exps = []
for t1, n1, l1, t2, n2, l2 in pairs:
    g = c320[1]; d = c320[2]
    r = (t2 / n2**g / np.exp(d*(l2-10))) / (t1 / n1**g / np.exp(d*(l1-10)))
    exps.append(np.log(r) / np.log(384/320))
print('M-exponent of the per-call time, three dh610 pairs (load-corrected):', np.round(exps, 2))
pM = float(np.mean(exps))
def t_call(N, M, mach, load):
    t = t_call_320(N, load)
    t *= (M/320.0)**pM
    if mach == 'macm3':
        t = t_call_320(N, 10.0) * (M/320.0)**pM * (1.27 if load < 20 else 1.74)   # logged macm3 / dh610-model ratios at N 1600 and 906
    return t
# macm3 / dh610 ratio at M 384, N 906 -> 1600, from logged t_jac against the dh610 M 320 model scaled by (384/320)^pM
for N, t, load in ((906, 2750, 28), (1600, 3696, 16.6)):
    pred = t_call_320(N, 10.0) * (384/320)**pM
    print(f'macm3 M 384 N {N}: logged {t} s (load {load}); dh610-model at load 10 {pred:.0f} s; ratio {t/pred:.2f}')

# ---- R6 out-of-sample check: fit on states with N <= 1409, predict calls*t for the last two M 320 states
calls = list(csv.DictReader(open(f'{OUT}/calls.csv')))
def logged_hours(fname):
    return sum(float(r['t_call']) for r in calls if r['file'].endswith(fname) and r['it'] != '0' and r['t_call'])
states = [('p5x_D3.0325_M320.json', 1723), ('p5x_D3.0310_M320.json', 2103)]
tot_log = sum(logged_hours(f) for f, _ in states)
rows = [r for r in calls if r['it'] != '0' and r['t_jac'] and r['file'].split('/')[-1].startswith(('pilot_D3.04', 'p5s_D3.0400', 'p5sr', 'p5x_D3.0350', 'p5x_D3.038750')) and 'nochart' not in r['file']]
y = np.log([float(r['t_jac']) for r in rows]); X = np.vstack([np.ones(len(rows)), np.log([float(r['steps']) for r in rows]), np.array([float(r['load']) - 10 for r in rows])]).T
cf, *_ = np.linalg.lstsq(X, y, rcond=None)
tot_pred = 0
for f, N in states:
    for r in calls:
        if r['file'].endswith(f) and r['it'] != '0' and r['t_call']:
            tot_pred += np.exp(cf[0] + cf[1]*np.log(N) + cf[2]*(float(r['load'])-10))
print(f'R6 out-of-sample: fit on N<=1409 states ({len(rows)} calls): gamma {cf[1]:.2f}; predicted call-seconds of D 3.0325 and 3.031 {tot_pred:.0f}, logged {tot_log:.0f}, ratio {tot_pred/tot_log:.2f}')
ctl = tot_pred*2
print(f'R6 control (t doubled): ratio {ctl/tot_log:.2f}')

# ---- yield: converged-solve call seconds / elapsed
print('yield inputs are in REPORT (computed there from logged timestamps)')

# ---- the march model
def K3_of(D, rho, D0=3.030, K0=1.78e6):
    return K0*np.exp(rho*(D0 - D))
def points(D_from, D_to, rho, F0=0.12, K0=1.78e6):
    # integrate dD / h(D), h = (F0/(6 K3))^(1/3)
    Ds = np.linspace(D_from, D_to, 2001); n = 0.0
    for a, b in zip(Ds[:-1], Ds[1:]):
        h = (F0/(6*K3_of(0.5*(a+b), rho, K0=K0)))**(1/3)
        n += (a-b)/h
    return n
rows_out = []
print('\nD-points needed (K3 growth rho per unit D; F0 0.12):')
for rho in (70, 100, 160, 250):
    row = dict(rho=rho)
    for Dt in (3.025, 3.020, 3.015, 3.010):
        row[f'to_{Dt}'] = points(3.030, Dt, rho)
    h010 = (0.12/(6*K3_of(3.010, rho)))**(1/3)
    row['h_at_3.010'] = h010
    rows_out.append(row); print({k: round(v, 4) if isinstance(v, float) else v for k, v in row.items()})
json.dump(dict(pM=pM, c320=c320, c320n=c320n), open(f'{OUT}/cost_params.json', 'w'))
with open(f'{OUT}/cost_points.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows_out[0].keys())); w.writeheader(); w.writerows(rows_out)

# ---- hours
print('\nhours to D 3.010 from 3.030 (5 Newton calls per point, or 3 Jacobians + chords; yield 0.75)')
tab = []
for M, mach, loads in ((320, 'dh610', (10, 15)), (384, 'macm3', (17, 30))):
    for lab_N, N in (('tilted 0.01-0.02 at m* 5e-4 (R1)', N_of_margin(5e-4, 320 if M == 320 else 384)), ('relayout [0.005,0.02]: R1 + 360..711', N_of_margin(5e-4, 320 if M == 320 else 384) + 540)):
        for rho in (70, 100, 160, 250):
            for calls_pp, lab in ((5, '5 Newton calls'), (3, '3 Jacobians + chords')):
                n = points(3.030, 3.010, rho)
                ts = [t_call(N, M, mach, l) for l in loads]
                hrs = [n*calls_pp*t/3600 for t in ts]
                tab.append(dict(M=M, mach=mach, layout=lab_N, N=int(N), rho=rho, calls=lab, points=n, t_call_lo=ts[0], t_call_hi=ts[1], hours_lo=hrs[0], hours_hi=hrs[1], wall_lo=hrs[0]/0.86, wall_hi=hrs[1]/0.65))
with open(f'{OUT}/cost_table.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(tab[0].keys())); w.writeheader(); w.writerows(tab)
for r in tab:
    if r['rho'] in (100, 160):
        print(f"M {r['M']} {r['mach']:5s} N {r['N']:>4} ({r['layout'][:9]}) rho {r['rho']:>3} {r['calls']:21s} pts {r['points']:5.1f} t_call {r['t_call_lo']:.0f}-{r['t_call_hi']:.0f} s  call-h {r['hours_lo']:.0f}-{r['hours_hi']:.0f}  wall-h (yield 0.86..0.65) {r['wall_lo']:.0f}-{r['wall_hi']:.0f}")
print('\ncumulative points (rho 100 / 160) to stop D, with #1201 identification of one extra point (F, P, Q):')
for Dt, idr in ((3.020, '0.87 / 0.21 / 0.94'), (3.015, '1.00 / 0.86 / 0.94'), (3.010, '1.00 / 0.97 / 1.00'), (3.025, '0.59 / 0.20 / 0.71')):
    print(f'  stop {Dt}: points {points(3.030, Dt, 100):.1f} / {points(3.030, Dt, 160):.1f}   identification {idr}')
print('\ncost per 0.001 of D, M 320 dh610, relayout N, 5 calls, load 10-15 (call-hours): ')
for rho in (100, 160):
    for D in (3.030, 3.025, 3.020, 3.015, 3.010):
        h = (0.12/(6*K3_of(D, rho)))**(1/3)
        N = N_of_margin(5e-4) + 540
        lo, hi = 5*t_call(N, 320, 'dh610', 10)/3600, 5*t_call(N, 320, 'dh610', 15)/3600
        print(f'  rho {rho} D {D}: h {h:.4f}  points/0.001 {0.001/h:.2f}  call-hours/0.001 {0.001/h*lo:.2f}-{0.001/h*hi:.2f}')
