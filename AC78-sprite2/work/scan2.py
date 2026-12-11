import sys, time, json; sys.path.insert(0, '/home/sprite/wac78/solver/matter')
from fluid_css_core import *
kk, lo, hi, nn, which, za = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), float(sys.argv[6])
import fluid_css_core as fcc
fcc.CN[0] = int(sys.argv[7]) if len(sys.argv) > 7 else 18
p = Par(arb(kk) if '/' not in kk else arb(int(kk.split('/')[0]))/int(kk.split('/')[1]))
ysc = float(sys.argv[8]) if len(sys.argv) > 8 else 0.0   # if > 0 the grid is in y = z_s / sqrt(k)
sk = float(p.sk.mid())
for i in range(nn + 1):
    zs = lo + (hi - lo) * i / nn
    if ysc > 0: zs = zs * sk
    t0 = time.time()
    try:
        r = trajectory_defect(zs, which, za, p)
        row = dict(k=kk, y=zs/sk, zs=zs, which=which, status=r['status'], steps=r['steps'], lam=float(r['lam']), t=time.time()-t0)
        if r['status'] == 'reach':
            row.update(d=float(r['d'].mid()), R0=float(r['R0'].mid()), xa=float(r['xa'].mid()), dl=float(r['dl'].mid()))
        else:
            row.update(dl=float(r['dl'].mid()), u=[float(x.mid()) for x in r['u']] if r['u'] else None)
    except Exception as e:
        row = dict(k=kk, y=zs/sk, zs=zs, which=which, status='err', err=repr(e)[:80], t=time.time()-t0)
    print(json.dumps(row), flush=True)
