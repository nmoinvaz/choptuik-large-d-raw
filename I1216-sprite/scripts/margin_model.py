#!/usr/bin/env python3
"""R5: margin m(D; A, kappa) = min_theta [ g(D) + b dth^2 + e A (phi_kappa(dth) - <phi_kappa>) ].  python -I margin_model.py"""
import csv, json
import numpy as np
from scipy.optimize import least_squares
th = np.linspace(-np.pi/2, np.pi/2, 4001)           # period pi
def phi(k):
    p = np.exp(k * (np.cos(2*th) - 1)); return p, p.mean()
def m_of(g, A, k, b, e, omega):
    p, pm = phi(k)
    return float(np.min(g + b*th**2 + omega*e*A*(p - pm)))
omega = lambda Delta: 2*np.pi/Delta
# (D, Delta, A, kappa, gap, margin, role)   gap = min(c-x) of the same state; margins: converged states, probes of 3.04315 (probe 2)
data = [
 (3.04315, 2.4315907, 1.45e-3, 5.5, 1.692e-6, 1.116e-3, 'fit'),
 (3.0430, 2.4303674, 1.45e-3, 5.5, -6.997e-6, 1.104e-3, 'fit'),
 (3.0425, 2.4262710, 1.45e-3, 5.5, -3.694e-5, 1.065e-3, 'fit'),
 (3.0400, 2.4053517, 1.45e-3, 5.5, -1.795e-4, 8.623e-4, 'fit'),
 (3.0350, 2.3611338, 1.45e-3, 5.5, -4.790e-4, 4.241e-4, 'fit'),
 (3.0325, 2.3376980, 1.45e-3, 5.5, -6.348e-4, 1.863e-4, 'fit'),
 (3.04315, 2.4315907, 7.25e-4, 5.5, 1.692e-6, 7.7e-4, 'fit (probe 2, A/2)'),
 (3.04315, 2.4315907, 1.45e-3, 2.0, 1.692e-6, 1.7e-3, 'HOLD-OUT (probe 2, kappa 2)'),
 (3.0350, 2.3611338, 2.5e-3, 5.5, -4.790e-4, 5.739e-4, 'HOLD-OUT (probe A 2.5e-3)'),
 (3.0325, 2.3376980, 2.5e-3, 5.5, -6.348e-4, 3.381e-4, 'HOLD-OUT (A 2.5e-3 replan)'),
 (3.0310, 2.3231652, 2.5e-3, 5.5, -7.374e-4, 1.917e-4, 'HOLD-OUT (A 2.5e-3 converged)'),
 (3.0300, 2.3132677, 2.5e-3, 5.5, -7.963e-4, 9.185e-5, 'HOLD-OUT (A 2.5e-3 fail state)'),
]
fit = [d for d in data if d[6].startswith('fit')]
hold = [d for d in data if d[6].startswith('HOLD')]
def res(par, rows):
    b, e = par
    return [np.log(max(m_of(d[4], d[2], d[3], b, e, omega(d[1])), 1e-9)) - np.log(d[5]) for d in rows]
best = None
for b0 in (0.01, 0.02, 0.05):
    for e0 in (0.1, 0.3, 1.0):
        try:
            s = least_squares(res, [b0, e0], args=(fit,), bounds=([1e-4, 1e-3], [1.0, 20.0]))
        except Exception as ex: continue
        if best is None or s.cost < best.cost: best = s
b, e = best.x
print('fit b_theta', b, 'e_t', e, 'cost', best.cost)
rows = []
for tag, rr, ee in (('model', data, e), ('control e_t=0', data, 0.0)):
    print(tag)
    for d in rr:
        m = m_of(d[4], d[2], d[3], b, ee, omega(d[1]))
        rows.append(dict(model=tag, D=d[0], A=d[2], kappa=d[3], gap=d[4], margin_obs=d[5], margin_pred=m, ratio=m/d[5], role=d[6]))
        print(f'   D {d[0]} A {d[2]:.2e} kappa {d[3]} gap {d[4]:.2e}: obs {d[5]:.3e} pred {m:.3e} ratio {m/d[5]:.2f}  {d[6]}')
with open('/home/sprite/out1216/r5_margin_model.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
json.dump(dict(b=b, e=e), open('/home/sprite/out1216/r5_params.json', 'w'))
