import csv,sys,collections
import numpy as np
from scipy.interpolate import CubicSpline
rows=list(csv.DictReader(open('/home/sprite/w361cs/hp/data/delta_all.csv')))
pts={}
for r in rows:
    try: D=float(r['D'])
    except: continue
    if 14<=D<=110 and r['kind'] in ('dd','qd','pinned','direct','chain') and r['Delta']:
        pts[D]=float(r['Delta'][:22])
Ds=np.array(sorted(pts)); cs=CubicSpline(Ds,[pts[d] for d in Ds])
# interpolation check: leave-one-out error
loo=[]
for k in range(5,len(Ds)-5,37):
    m=np.ones(len(Ds),bool); m[k]=False
    c2=CubicSpline(Ds[m],[pts[d] for d in Ds[m]]); loo.append(abs(c2(Ds[k])-pts[Ds[k]]))
print("spline leave-one-out max err %.1e"%max(loo))
files=sys.argv[1:]
by=collections.defaultdict(dict)
for f in files:
    for r in csv.reader(open(f)):
        try: D=float(r[0])
        except: continue
        by[D][(int(r[1]),int(r[2]))]=float(r[3])
keys=sorted({k for v in by.values() for k in v})
print("D", keys)
for D in sorted(by,reverse=True):
    print("%8.3f"%D," ".join(("%+.1e"%(by[D][k]-float(cs(D))) if k in by[D] else "    -    ") for k in keys))
