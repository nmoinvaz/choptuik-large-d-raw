#!/usr/bin/env python3
"""R4 fit and hold-out.  python -I m_fit.py  (needs m_model_spectra.csv from m_model.py, and the ladder CSV)"""
import sys, csv, json, glob, os
sys.path.insert(0, '/home/sprite/out1216/scripts')
import numpy as np
from scipy.optimize import least_squares
from spectra import load, dft_ld
RAW='/home/sprite/raw1216'; WT='/home/sprite/w1216'

# --- fixed-range slope k in [30,72] for every stored state (same range at every M)
def slope_fixed(meta, z, x=0.005, k0=30, k1=72):
    M = meta['M']; nodes = meta['nodes']
    b = min(range(len(nodes)), key=lambda i: abs(nodes[i]-x)); base = 2*M+4*M*b
    out = []
    for fi, odd in ((0, True), (3, False)):
        f = z[base+fi*M: base+(fi+1)*M]
        c = np.abs(dft_ld(f, odd))[:M//2]; c = c/c[1:].max()
        k = np.arange(k0, k1+1)
        A = np.vstack([np.ones(k.size), k]).T
        coef, *_ = np.linalg.lstsq(A, np.log(c[k].astype(float)), rcond=None)
        out.append(-coef[1])
    return float(np.mean(out))

spec = list(csv.DictReader(open('/home/sprite/out1216/m_model_spectra.csv')))
files = {}
for r in spec:
    for base in (f'{WT}/hp/data/lowD_states', f'{RAW}/I1153-dh610/pilot', f'{RAW}/I1153-macm3/m384'):
        p = f'{base}/{r["file"]}'
        if os.path.exists(p): files[r['file']] = p
srows = []
for r in spec:
    meta, z = load(files[r['file']])
    srows.append(dict(file=r['file'], D=float(r['D']), M=int(r['M']), tilted=int(r['tilted']), s_fixed=slope_fixed(meta, z)))
with open('/home/sprite/out1216/m_model_sfixed.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(srows[0].keys())); w.writeheader(); w.writerows(srows)

# --- Delta ladder
lad = list(csv.DictReader(open(f'{WT}/hp/data/delta_dd_lowD.csv')))
def dval(r): return float(r['Delta_hi']) , float(r['Delta_lo'])
byD = {}
for r in lad:
    if r['status'] != 'clean': continue
    byD.setdefault(round(float(r['D']), 6), {})[int(r['M'])] = r
def diff(D, M1, M2):
    a, b = byD[D][M1], byD[D][M2]
    return (float(a['Delta_hi']) - float(b['Delta_hi'])) + (float(a['Delta_lo']) - float(b['Delta_lo']))
sD = {}
for r in srows:
    if not r['tilted']:
        sD.setdefault(round(r['D'], 6), []).append(r['s_fixed'])
sD = {D: float(np.mean(v)) for D, v in sD.items()}
# tilted s at M 320 / 384 pairs
sT = {}
for r in srows:
    if r['tilted']: sT.setdefault((round(r['D'], 6), r['M']), r['s_fixed'])
print('s_fixed x-chart by D', sD)
print('s_fixed tilted', {k: round(v, 5) for k, v in sT.items()})

pairs = []   # (D, M1, M2, d, s, source)
for D in sorted(byD):
    Ms = sorted(byD[D])
    Ds = round(D, 6)
    if Ds not in sD: continue
    for i in range(len(Ms)-1):
        M1, M2 = Ms[i], Ms[i+1]
        d = diff(D, M1, M2)
        pairs.append((D, M1, M2, abs(d), sD[Ds], 'x'))
for D in (3.04315, 3.043, 3.0425):
    d = None
    # tilted M 320 vs 384 Delta from the stored meta
    mD = {}
    for r in spec:
        if r['tilted'] == '1' and abs(float(r['D'])-D) < 1e-9 and r['file'].startswith('pilot_'):
            mD[int(r['M'])] = r
    if 320 in mD and 384 in mD:
        meta1, z1 = load(files[mD[320]['file']]); meta2, z2 = load(files[mD[384]['file']])
        d = abs(z1[-1]-z2[-1]) if False else None
    sT_D = sT.get((D, 384), None)
    pairs.append((D, 320, 384, {3.04315: 1.0079019542628843e-10, 3.043: 1.042e-10, 3.0425: 1.164e-10}[D], sT_D, 't'))
print('pairs:'); [print('  ', p) for p in pairs]

def model_d(a, b, s, M1, M2):
    return np.exp(a - b*s*M1) - np.exp(a - b*s*M2)

fit = [p for p in pairs if p[5] == 'x' and p[0] in (3.05, 3.05625)]
hold = [p for p in pairs if p not in fit]
def res(par, rows, sfun=lambda p: p[4]):
    a, b = par
    return [np.log(model_d(a, b, sfun(p), p[1], p[2])) - np.log(p[3]) for p in rows]
sol = least_squares(res, x0=[2.0, 0.8], args=(fit,))
a, b = sol.x
print('fit a,b =', a, b, ' in-sample log residuals', np.round(res(sol.x, fit), 3))
rows_out = []
for tag, rows, sfun in (('model', pairs, lambda p: p[4]), ('control s const at D 3.05', pairs, lambda p: sD[3.05])):
    print(tag)
    for p in rows:
        pr = model_d(a, b, sfun(p), p[1], p[2])
        ratio = pr/p[3]
        role = 'fit' if p in fit else 'HOLD-OUT'
        print(f'   D {p[0]:<8} M {p[1]}->{p[2]}  obs {p[3]:.3e}  pred {pr:.3e}  ratio {ratio:.2f} {role} {p[5]}')
        rows_out.append(dict(model=tag, D=p[0], M1=p[1], M2=p[2], obs=p[3], pred=pr, ratio=ratio, role=role, src=p[5]))
with open('/home/sprite/out1216/m_fit_holdout.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows_out[0].keys())); w.writeheader(); w.writerows(rows_out)
json.dump(dict(a=a, b=b), open('/home/sprite/out1216/m_fit_params.json', 'w'))
