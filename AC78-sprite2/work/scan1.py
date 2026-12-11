import sys, time, json; sys.path.insert(0, '/home/sprite/wac78/solver/matter')
from fluid_css_core import *
kk, lo, hi, nn, which, za = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), float(sys.argv[6])
p = Par(arb(kk) if '/' not in kk else arb(int(kk.split('/')[0]))/int(kk.split('/')[1]))
for i in range(nn + 1):
    zs = lo + (hi - lo) * i / nn
    t0 = time.time()
    try:
        r = trajectory_defect(zs, which, za, p)
        row = dict(k=kk, zs=zs, which=which, status=r['status'], steps=r['steps'], lam=float(r['lam']), t=time.time()-t0)
        if r['status'] == 'reach':
            row.update(d=float(r['d'].mid()), R0=float(r['R0'].mid()), xa=float(r['xa'].mid()), dl=float(r['dl'].mid()))
        else:
            row.update(dl=float(r['dl'].mid()), u=[float(x.mid()) for x in r['u']] if r['u'] else None)
    except Exception as e:
        row = dict(k=kk, zs=zs, which=which, status='err', err=repr(e)[:80], t=time.time()-t0)
    print(json.dumps(row), flush=True)
