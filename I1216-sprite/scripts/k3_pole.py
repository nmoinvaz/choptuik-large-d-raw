#!/usr/bin/env python3
"""Is K3(D) a pole or an exponential?  python -I k3_pole.py"""
import numpy as np
from scipy.optimize import least_squares
D = np.array([3.040, 3.035, 3.0325, 3.031, 3.030]); K = np.array([5.7e5, 7.54e5, 9.58e5, 1.221e6, 1.776e6])
y = np.log(K)
def pole(p, D): return p[0] - p[1]*np.log(D - p[2])
def expo(p, D): return p[0] + p[1]*(3.04 - D)
def fit(model, p0, idx, bounds=None):
    kw = {} if bounds is None else dict(bounds=bounds)
    return least_squares(lambda p: model(p, D[idx]) - y[idx], p0, **kw)
allx = np.arange(5)
sp = fit(pole, [13, 0.6, 3.025], allx, ([5, 0.01, 2.9], [30, 10, 3.0299])); se = fit(expo, [13.2, 50], allx)
print('pole fit: lnK0 %.2f q %.2f D_p %.4f rss %.4f' % (sp.x[0], sp.x[1], sp.x[2], 2*sp.cost)); print('exp fit: rate %.1f rss %.4f' % (se.x[1], 2*se.cost))
loo = []
for i in range(5):
    idx = np.array([j for j in range(5) if j != i])
    s = fit(pole, [13, 0.6, 3.025], idx, ([5, 0.01, 2.9], [30, 10, 3.0299])); loo.append(s.x[2])
    e = fit(expo, [13.2, 50], idx)
    print(f'leave out D {D[i]}: pole D_p {s.x[2]:.4f} q {s.x[1]:.2f}; predicted K {np.exp(pole(s.x, D[i])):.3e}, exponential predicted {np.exp(expo(e.x, D[i])):.3e}, observed {K[i]:.3e}')
print('D_p over leave-one-out: min %.4f max %.4f' % (min(loo), max(loo)))
