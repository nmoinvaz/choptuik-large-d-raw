import time, sys
sys.path.insert(0,'/home/sprite/wac22b/solver/harmony/brownian')
import mpmath as mp
import sing
mp.mp.dps=90
K=36
for kind,s,pair in (('sqrt',-mp.mpf('0.1'),False),):
    case=dict(name='x',kind=kind,s=s,pair=pair)
    r=mp.mpf('0.05'); M=128
    fs=[sing.planted_value(u,case) for u in sing.circle_nodes(r,M)]
    a=sing.cauchy([(r,M,fs)],K)[0]
    t=time.time()
    cs=[a[k]*mp.mpf('0.1')**k for k in range(len(a))]
    P,Q,R=sing.da_solve(cs,2,10,10)
    print('solve',time.time()-t, flush=True)
    t=time.time()
    pts=sing.da_family(cs,Lmax=3,depth=2)
    print(len(pts), time.time()-t, flush=True)
    res=sing.da_singularity(a,0.1,Lmax=3,depth=2)
    print(kind, pair, mp.nstr(res['s'],6), mp.nstr(res['e'],5), mp.nstr(res['spread_s'],2), res['support'],res['napprox'], round(time.time()-t,1))
