#!/usr/bin/env python3
"""R3b: where the quadratic predictor's error sits.  python -I z_sections.py"""
import sys, json, csv
sys.path.insert(0, '/home/sprite/out1216/scripts')
import numpy as np
RAW = '/home/sprite/raw1216'
def ld(p):
    d = np.load(p, allow_pickle=False); meta = json.loads(str(d['meta']))
    return meta, d['zh'].astype(np.longdouble) + d['zl'].astype(np.longdouble)
def sections(M, K=21):
    s = {'p1': (0, M), 'c0': (M, 2*M)}
    for b in range(K): s[f'n{b}'] = (2*M + 4*M*b, 2*M + 4*M*(b+1))
    s['hor'] = (2*M + 4*M*K, 4*M + 4*M*K); s['Delta'] = (4*M + 4*M*K, 4*M + 4*M*K + 1)
    return s
def lagr(Ds, zs, D):
    out = 0
    for i in range(3):
        w = 1.0
        for j in range(3):
            if j != i: w *= (D - Ds[j])/(Ds[i] - Ds[j])
        out = out + w*zs[i]
    return out
def grouped(M):
    s = sections(M); g = {}
    g['p1'] = s['p1']; g['c0'] = s['c0']
    g['nodes0-6 (x<=0.01)'] = (s['n0'][0], s['n6'][1]); g['node7 (x=0.02)'] = s['n7']
    g['nodes8-20'] = (s['n8'][0], s['n20'][1]); g['horizon'] = s['hor']; g['Delta'] = s['Delta']
    return g
# planted
M = 32; rng = np.random.default_rng(1); L = 88*M + 1
z0, a, b = rng.normal(size=(3, L)).astype(np.longdouble)
Dl = [3.035, 3.03875, 3.040]; Dt = 3.0325
f = lambda D: z0 + a*(D-3.03) + b*(D-3.03)**2
pr = lagr(Dl, [f(d) for d in Dl], Dt); err = float(np.abs(pr - f(Dt)).max()/np.abs(f(Dt)).max())
prs = lagr([Dl[1], Dl[0], Dl[2]], [f(d) for d in Dl], Dt); errs = float(np.abs(prs - f(Dt)).max()/np.abs(f(Dt)).max())
print(f'planted: exact quadratic error {err:.1e} (rule <= 1e-12); labels swapped {errs:.1e} (rule > 1e-4)')
cases = [
 ('M320 3.0325 from 3.035,3.03875,3.040', 'I1153-dh610/pilot', ['p5x_D3.0350_M320', 'p5x_D3.038750_M320', 'p5s_D3.0400_M320'], 'I1153-dh610/pilot/p5x_D3.0325_M320.npz', 3.0325),
 ('M384 3.033 from 3.036,3.038,3.0425', 'I1153-macm3/m384', ['q384_D3.0360_M384', 'q384_D3.0380_M384', None], 'I1153-macm3/m384/q384_D3.0330_M384.npz', 3.033),
]
rows = []
for name, folder, srcs, target, Dt in cases:
    zs, Ds = [], []
    for s in srcs:
        if s is None:
            p = f'{RAW}/I1153-dh610/pilot/pilot_D3.0425_M384.npz'
        else:
            p = f'{RAW}/{folder}/{s}.npz'
        m, z = ld(p); zs.append(z); Ds.append(m['D'])
    mt, zt = ld(f'{RAW}/{target}')
    M = mt['M']; zp = lagr(Ds, zs, Dt); e = zp - zt
    tot = float((e**2).sum())
    print(name, 'Ds', Ds, 'total |err|2', tot**0.5, 'max|err|', float(np.abs(e).max()), ' Delta err', float(e[-1]))
    for g, (lo, hi) in grouped(M).items():
        sq = float((e[lo:hi]**2).sum()); rel = float((e[lo:hi]**2).sum()**0.5 / (zt[lo:hi]**2).sum()**0.5)
        print(f'    {g:22s} share of err^2 {sq/tot:6.3f}   |err|_2 {sq**0.5:.3e}   rel to its own norm {rel:.2e}')
        rows.append(dict(case=name, section=g, share=sq/tot, err2=sq**0.5, rel=rel))
    # p1 and c0 error by harmonic band
    for fld, (lo, hi), odd in (('p1', (0, M), True), ('c0', (M, 2*M), False)):
        j = np.arange(M, dtype=np.longdouble); tw = np.exp(-1j*np.pi*j/M) if odd else 1
        k = np.arange(M, dtype=np.longdouble)
        W = np.exp(-2j*np.pi*np.outer(k, j)/M)
        ce = np.abs(W @ (e[lo:hi]*tw)/M)[:M//2]; ct = np.abs(W @ (zt[lo:hi]*tw)/M)[:M//2]
        bands = [(0, 8), (8, 40), (40, 100), (100, M//2)]
        print('    ' + fld + ' error by harmonic band (k range: err share, true-coefficient share): ' + '; '.join(f'{a}-{b}: {float((ce[a:b]**2).sum()/(ce**2).sum()):.3f}, {float((ct[a:b]**2).sum()/(ct**2).sum()):.3f}' for a, b in bands))
with open('/home/sprite/out1216/r3b_sections.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
