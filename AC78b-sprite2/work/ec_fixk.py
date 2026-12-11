"""Solutions of the EC branch at given k: Newton in (y, ln R0) at fixed k from the continuation records, then a JSON that
fluid_css_modes.build reads.  usage: ec_fixk.py OUTDIR K1 K2 ... (records: ~/outac78b/ec/{pilot075,branch_B,branch_C,branch_D}.jsonl)"""
import sys, json, math, glob, os
sys.path.insert(0, '/home/sprite/outac78b/work')
import numpy as np
import ec_cont as ec
from flint import arb
import fluid_css_core as fc

recs = []
for f in ['pilot075', 'branch_B', 'branch_C', 'branch_D']:
    p = os.path.expanduser('~/outac78b/ec/%s.jsonl' % f)
    if os.path.exists(p):
        for l in open(p):
            d = json.loads(l)
            recs.append((float(arb(d['k']).mid()), float(arb(d['y']).mid()), float(arb(d['lnR0']).mid()), d))
recs.sort(key=lambda t: t[0])
ks = np.array([r[0] for r in recs])
outdir = sys.argv[1]
os.makedirs(outdir, exist_ok=True)
os.environ.setdefault('ECH', '1e-10')
for kstr in sys.argv[2:]:
    kt = float(kstr)
    # nearest 3 records for a quadratic predictor
    idx = np.argsort(np.abs(ks - kt))[:3]
    idx = sorted(idx)
    yy = np.polyfit(ks[idx], [recs[i][1] for i in idx], 2)
    ll = np.polyfit(ks[idx], [recs[i][2] for i in idx], 2)
    y0, l0 = np.polyval(yy, kt), np.polyval(ll, kt)
    u = [arb(kstr), arb(repr(float(y0))), arb(repr(float(l0)))]
    ucon = ([1.0, 0.0, 0.0], u)
    log = lambda s: print(s, flush=True)
    un, f0, info, ok = ec.solve_newton(u, 0.5, ucon, log, tol=1e-18, maxit=30)
    if not ok:
        print('FAILED', kstr); continue
    p = ec.make_p(arb(kstr))
    sk = p.sk
    zs = (un[1] * sk).mid()
    R0 = un[2].exp()
    d = dict(k=kstr if '.' in kstr else str(kstr), zs=zs.str(30, radius=False), ys_z=un[1].str(25, radius=False), R0=R0.str(25, radius=False),
             lnR0=un[2].str(25, radius=False), which=0, za=0.05, cn=26, F=f0, lam=info['lam'])
    # k as a string with full digits for fm.build
    d['k'] = arb(kstr).str(20, radius=False)
    json.dump(d, open(os.path.join(outdir, 'ec_k%s.json' % kstr), 'w'), indent=1)
    print('SOLVED k=%s y=%s R0=%s' % (kstr, d['ys_z'][:16], d['R0'][:12]), flush=True)
