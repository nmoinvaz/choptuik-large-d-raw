#!/usr/bin/env python3
"""R4: M needed for an error of 1e-6.  python -I m_model.py  (reads stored states; writes m_model_*.csv)"""
import sys, json, glob, csv, os
sys.path.insert(0, '/home/sprite/out1216/scripts')
import numpy as np
from spectra import load, dft_ld

RAW = '/home/sprite/raw1216'; WT = '/home/sprite/w1216'

def slope_node(meta, z, x=0.005, kmin=30, kfrac=0.375):
    M = meta['M']; nodes = meta['nodes']
    b = min(range(len(nodes)), key=lambda i: abs(nodes[i]-x)); base = 2*M + 4*M*b
    rates = []
    for fi, (name, odd) in enumerate([('p', True), ('c', False)]):
        fi_ = 0 if name == 'p' else 3
        f = z[base+fi_*M: base+(fi_+1)*M]
        c = np.abs(dft_ld(f, odd))[:M//2]
        c = c/c[1:].max()
        k = np.arange(M//2)
        kmax = int(kfrac*M)
        sel = (k >= kmin) & (k <= kmax) & (c > 1e-17)
        A = np.vstack([np.ones(sel.sum()), k[sel]]).T
        y = np.log(c[sel].astype(float))
        coef, *_ = np.linalg.lstsq(A, y, rcond=None)
        rates.append(-coef[1])
    return float(np.mean(rates)), [float(r) for r in rates]

def main():
    files = []
    files += sorted(glob.glob(f'{WT}/hp/data/lowD_states/lowDhm_x0.000157-0.975_D3.0[5-8]*_M*.npz'))
    files += sorted(glob.glob(f'{WT}/hp/data/lowD_states/lowDhm_x0.000313-0.95_D3.0[78]*_M*.npz'))
    files += sorted(glob.glob(f'{RAW}/I1153-dh610/pilot/*.npz')) + sorted(glob.glob(f'{RAW}/I1153-macm3/m384/*.npz'))
    rows = []
    for f in files:
        b = os.path.basename(f)
        if any(t in b for t in ['fail', 'ckpt', 'failed', 'astray', '_F', 'Fnew', 'probe', 'nonfinite', 'selftest', 'cut1', 'startonly', 'replan_', '_p1_', 'p5xa', 'p5xp', 'p5xr', 'q384p']):
            continue
        try:
            meta, z = load(f)
        except Exception as e:
            continue
        if 'D' not in meta or z.size != 88*meta['M']+1:
            continue
        s, parts = slope_node(meta, z)
        rows.append(dict(file=b, D=meta['D'], M=meta['M'], tilted=int('A' in meta), s=s, s_p=parts[0], s_c=parts[1], Delta=meta.get('Delta')))
        print(rows[-1], flush=True)
    with open('/home/sprite/out1216/m_model_spectra.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
main()
