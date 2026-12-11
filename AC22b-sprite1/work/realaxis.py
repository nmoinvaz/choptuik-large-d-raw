import sys, csv
sys.path.insert(0,'/home/sprite/wac22b/solver/harmony/brownian')
import mpmath as mp, sing
mp.mp.dps=90
fn=sys.argv[1]; c=mp.mpf(sys.argv[2]); scale=0.15
rows=list(csv.reader(open(fn)))[1:]
b=[mp.mpf(r[1]) for r in rows]
print('center',c,'  K: strongest cluster of zeros on the negative real u axis (|Im u|<0.003, tolerance 5%): u, support/approximants, median exponent')
for K in (28,32,36,40,44,48,52,56,60):
    if K>len(b): break
    cs=[b[k]*mp.mpf(scale)**k for k in range(K)]
    pts=sing.da_family(cs,Lmax=4,depth=2,rmax=4)
    nap=len(set((p[2],p[3],p[4]) for p in pts))
    real=[p for p in pts if abs(mp.im(c+p[0]*scale))<0.003 and mp.re(c+p[0]*scale)<-0.005]
    best=None
    for p in real:
        mem={}
        for q in real:
            if abs(q[0]-p[0])<0.05*abs(p[0]):
                key=(q[2],q[3],q[4])
                if key not in mem: mem[key]=q
        if best is None or len(mem)>best[0]: best=(len(mem),p,mem)
    if best:
        n,p,mem=best
        us=sorted(mp.re(c+m[0]*scale) for m in mem.values()); es=sorted(mp.re(m[1]) for m in mem.values())
        print('  K=%2d  u = %s  support %d/%d  e_med %s'%(K,mp.nstr(us[len(us)//2],5),n,nap,mp.nstr(es[len(es)//2],4)),flush=True)
    else:
        print('  K=%2d  none'%K,flush=True)
