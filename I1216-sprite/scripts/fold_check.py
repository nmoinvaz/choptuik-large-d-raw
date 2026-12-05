#!/usr/bin/env python3
"""Slope-growth test of Delta(D) against a sqrt(D-3) law and a fold at D_w.  python -I fold_check.py"""
import numpy as np
def ratio(Dw, p, d1, d2):
    f = lambda d: (d - Dw)**(-p)
    return f(d2)/f(d1)
mid1, mid2 = (3.036 + 3.033)/2, (3.031 + 3.030)/2
S1 = (2.3702492724117818 - 2.3424617826774927)/0.003
S2 = (2.3231651839797692 - 2.3132677467)/0.001            # 3.030: the unconverged call-3 state of the second attempt, |F| 1.5e-7
print(f'slopes: {S1:.4f} (3.036-3.033), {S2:.4f} (3.031-3.030); ratio {S2/S1:.4f}')
print('sqrt(D-3) law ratio', ratio(3.0, 0.5, mid1, mid2), '; fold at 3.02995', ratio(3.02995, 0.5, mid1, mid2), '; fold at the node wall 3.0272', ratio(3.0272, 0.5, mid1, mid2))
# planted: a synthetic Delta with a fold at 3.02995 must give a ratio near 2.9, a sqrt(D-3) one near 1.064
for name, Dw in (('planted fold 3.02995', 3.02995), ('planted sqrt(D-3)', 3.0)):
    Df = lambda d: 2.2 + 3.0*np.sqrt(d - Dw)
    s1 = (Df(3.036) - Df(3.033))/0.003; s2 = (Df(3.031) - Df(3.030))/0.001
    print(name, 'ratio', s2/s1)
