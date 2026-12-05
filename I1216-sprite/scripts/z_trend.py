#!/usr/bin/env python3
"""R3b trend: predictor error by section for the M 320 hold-outs at D 3.035, 3.0325, 3.031 (absolute 2-norms).  python -I z_trend.py"""
import sys, json
sys.path.insert(0, '/home/sprite/out1216/scripts')
import numpy as np
exec(open('/home/sprite/out1216/scripts/z_sections.py').read().split('# planted')[0])   # reuse ld, sections, lagr, grouped
P = f'{RAW}/I1153-dh610/pilot/'
cases = [
 ('3.035 from 3.03875, 3.040, 3.0425', ['p5x_D3.038750_M320', 'p5s_D3.0400_M320', 'pilot_D3.0425_M320'], 'p5x_D3.0350_M320'),
 ('3.0325 from 3.035, 3.03875, 3.040', ['p5x_D3.0350_M320', 'p5x_D3.038750_M320', 'p5s_D3.0400_M320'], 'p5x_D3.0325_M320'),
 ('3.031 from 3.0325, 3.035, 3.03875', ['p5x_D3.0325_M320', 'p5x_D3.0350_M320', 'p5x_D3.038750_M320'], 'p5x_D3.0310_M320'),
]
for name, srcs, tgt in cases:
    zs, Ds = [], []
    for s in srcs:
        m, z = ld(P + s + '.npz'); zs.append(z); Ds.append(m['D'])
    mt, zt = ld(P + tgt + '.npz'); M = mt['M']
    Dt = mt['D']; e = lagr(Ds, zs, Dt) - zt
    Pi = float(np.prod([Dt - d for d in Ds]))
    out = [f"{name}: Pi {Pi:.3e}, Delta err {float(e[-1]):+.3e} (implies Delta''' {-6*float(e[-1])/Pi:+.3e})"]
    g = grouped(M)
    j = np.arange(M, dtype=np.longdouble); tw = np.exp(-1j*np.pi*j/M)
    kk = np.arange(M, dtype=np.longdouble); W = np.exp(-2j*np.pi*np.outer(kk, j)/M)
    ce = np.abs(W @ (e[0:M]*tw)/M)[:M//2]
    bands = [(0, 8), (8, 40), (40, 100), (100, M//2)]
    out.append('   p1 err 2-norm by band k0-8, 8-40, 40-100, 100+: ' + ', '.join(f'{float(np.sqrt((ce[a:b]**2).sum())):.2e}' for a, b in bands))
    out.append('   nodes0-6 {:.2e}  node7 {:.2e}  nodes8-20 {:.2e}  horizon {:.2e}'.format(*[float(np.sqrt((e[lo:hi]**2).sum())) for lo, hi in (g['nodes0-6 (x<=0.01)'], g['node7 (x=0.02)'], g['nodes8-20'], g['horizon'])]))
    # per unit Pi
    out.append('   per |Pi|: p1(8-40) {:.2e}, p1(40-100) {:.2e}, nodes0-6 {:.2e}'.format(float(np.sqrt((ce[8:40]**2).sum()))/abs(Pi), float(np.sqrt((ce[40:100]**2).sum()))/abs(Pi), float(np.sqrt((e[g['nodes0-6 (x<=0.01)'][0]:g['nodes0-6 (x<=0.01)'][1]]**2).sum()))/abs(Pi)))
    print('\n'.join(out))
