#!/usr/bin/env python3
"""R8 hold-out: fit G6(D) on states D >= 3.0325 (5 M 320 states), predict D 3.031 and the unconverged D 3.030 state.  python -I g6_holdout.py"""
import sys, csv, json
sys.path.insert(0, '/home/sprite/out1216/scripts')
import numpy as np
from spectra import load
rows = {}
for r in csv.DictReader(open('/home/sprite/out1216/r8_node_wall.csv')):
    if r['M'] == '320': rows.setdefault(round(float(r['D']), 6), float(r['G6']))
D = np.array(sorted(d for d in rows if d >= 3.0325 - 1e-9)); g = np.array([rows[d] for d in D])
print('fit set', list(D), np.round(g, 6))
def G6_of(path):
    meta, z = load(path); z = np.array(z, float); M = meta['M']; i = meta['nodes'].index(0.01)
    return meta['D'], float((z[2*M + 4*M*i + 3*M: 2*M + 4*M*i + 4*M] - 0.01).min())
obs = {}
for lab, p in (('3.030 fail state of attempt 2 (A 2.5e-3)', '/home/sprite/raw1216/I1153-dh610/pilot/p5x_D3.0300_M320_fail.npz'), ('3.030 fail state of attempt 1 (A 2.5e-3)', '/home/sprite/raw1216/I1153-dh610/pilot/cut1_p5x_D3.0300_M320_fail.npz')):
    d, v = G6_of(p); obs[lab] = (d, v); print(lab, 'D', d, 'G6', v)
c1 = np.polyfit(D, g, 1); c2 = np.polyfit(D, g, 2)
best = None
for Dn in np.linspace(2.95, 3.0324, 500):
    e = D - Dn
    A = np.vstack([np.ones(len(D)), np.log(e)]).T; c, *_ = np.linalg.lstsq(A, np.log(g), rcond=None); rr = float(np.sum((A@c - np.log(g))**2))
    if best is None or rr < best[0]: best = (rr, Dn, c)
for tgt in (3.031, 3.030):
    p1 = np.polyval(c1, tgt); p2 = np.polyval(c2, tgt); p3 = float(np.exp(best[2][0] + best[2][1]*np.log(tgt - best[1])))
    o = rows.get(round(tgt, 6)) if tgt == 3.031 else list(obs.values())[0][1]
    print(f'D {tgt}: predicted linear {p1:.3e} quadratic {p2:.3e} power {p3:.3e}; observed {o:.3e}; ratios {p1/o:.2f} {p2/o:.2f} {p3/o:.2f}')
print('zeros of the fit on D >= 3.0325: linear', -c1[1]/c1[0], ' quadratic', [r.real for r in np.roots(c2) if abs(r.imag) < 1e-12 and 2.9 < r.real < 3.1], ' power Dn', best[1])
