#!/usr/bin/env python3
"""R8: c - x at the nodes 0.01 and 0.02 against D.  python -I node_wall.py"""
import sys, json, glob, os, csv
sys.path.insert(0, '/home/sprite/out1216/scripts')
import numpy as np
from spectra import load
RAW = '/home/sprite/raw1216'
rows = []
for folder in ('I1153-dh610/pilot', 'I1153-macm3/m384'):
    for jf in sorted(glob.glob(f'{RAW}/{folder}/*.json')):
        b = os.path.basename(jf)
        if any(t in b for t in ['probe', 'nonfinite', 'cut1', 'startonly', 'p5xp', 'p5xa', 'nochart', 'p5r', 'valley', 'q384p', 'p5xr', 'replan']): continue
        j = json.load(open(jf))
        if not j.get('converged') or 'D' not in j: continue
        npz = jf[:-5] + '.npz'
        if not os.path.exists(npz): continue
        meta, z = load(npz); z = np.array(z, float); M = meta['M']; nodes = meta['nodes']
        def fld(node_x, k):
            i = nodes.index(node_x); return z[2*M + 4*M*i + k*M: 2*M + 4*M*i + (k+1)*M]
        r = [json.loads(l) for l in open(jf[:-5] + '.jsonl')][-1]
        G6 = float((fld(0.01, 3) - 0.01).min()); G7 = float((fld(0.02, 3) - 0.02).min()); G5 = float((fld(0.005, 3) - 0.005).min())
        wrong6 = float((fld(0.01, 2) - 0.01).min())     # field a instead of c: the control
        rows.append(dict(file=b, D=j['D'], M=M, A=j.get('A'), margin=r['margin_min'], G6=G6, G7=G7, G5=G5, wrong_a_minus_x=wrong6, gap=r['gap_min']))
rows.sort(key=lambda r: (r['M'], -r['D']))
for r in rows: print(f"D {r['D']:<8} M {r['M']} A {r['A']}: margin {r['margin']:.3e}  G6 {r['G6']:.3e}  G7 {r['G7']:.3e}  G5 {r['G5']:.3e}  | gap {r['gap']:.3e}")
ok = all(r['margin'] <= r['G6'] + 1e-12 for r in rows)
print('check (1): margin <= G6 in all', len(rows), 'states:', ok)
bad = [r['D'] for r in rows if r['margin'] > r['wrong_a_minus_x'] + 1e-12]
print('control (field a - x in place of c - x): margin <= it fails in', len(bad), 'states (must be >= 1):', bad[:5])
with open('/home/sprite/out1216/r8_node_wall.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
# extrapolation of G6 to 0 on the converged M 320 states with D <= 3.0425 (dedupe by D)
sel = {}
for r in rows:
    if r['M'] == 320 and r['D'] <= 3.0425 + 1e-9: sel.setdefault(round(r['D'], 6), r)
D = np.array(sorted(sel)); g = np.array([sel[d]['G6'] for d in D])
print('states in the fit:', list(D), np.round(g, 6))
res = {}
for lab, f in (('linear', lambda d, g: np.polyfit(d, g, 1)), ('quadratic', lambda d, g: np.polyfit(d, g, 2))):
    c = f(D, g); roots = [r.real for r in np.roots(c) if abs(r.imag) < 1e-12 and 2.9 < r.real < 3.1]
    res[lab] = roots; print(lab, 'zero of G6 at D =', roots, ' max residual', float(np.abs(np.polyval(c, D) - g).max()))
# power: G6 = a (D - Dn)^q  via scan of Dn
best = None
for Dn in np.linspace(2.95, 3.028, 400):
    e = D - Dn
    if (e <= 0).any(): continue
    A = np.vstack([np.ones(len(D)), np.log(e)]).T; c, *_ = np.linalg.lstsq(A, np.log(g), rcond=None)
    rr = float(np.sum((A@c - np.log(g))**2))
    if best is None or rr < best[0]: best = (rr, Dn, c)
print('power-law fit G6 = a (D - Dn)^q: Dn', best[1], 'q', best[2][1], 'rss', best[0])
# the same on M 384 states
sel4 = {}
for r in rows:
    if r['M'] == 384: sel4.setdefault(round(r['D'], 6), r)
D4 = np.array(sorted(sel4)); g4 = np.array([sel4[d]['G6'] for d in D4]); print('M 384:', list(D4), np.round(g4, 6))
c4 = np.polyfit(D4, g4, 1); print('M 384 linear zero:', [r.real for r in np.roots(c4)])
# discriminating control (the field-a control above was vacuous: a - x is far above every margin)
viol = [r['D'] for r in rows if r['margin'] > r['G6'] - 1.5e-3 + 1e-12]
print('control 2 (G6 lowered by 1.5e-3): margin <= G6 - 1.5e-3 fails in', len(viol), 'states (must be >= 1):', viol[:6])
