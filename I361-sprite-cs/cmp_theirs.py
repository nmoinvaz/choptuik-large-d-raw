import sys; sys.path.insert(0,"/home/sprite/w361cs/solver/inner_conv")
import numpy as np
from series_second import *
theirs={70:1.7869374097408,50:1.8416623150947,40:1.8885706329841,35:1.9215684156674,30:1.9653565497414,27:1.9803532979167,24:1.8120798377776}
J=int(sys.argv[1]); lam=0.25; M=int(sys.argv[2]) if len(sys.argv)>2 else 9
Sinf,vinf,_=inf_at_J(M,J,"/home/sprite/out361cs/states/inf_M%d_J46.npy"%M,lam=lam)
v=None
for D in (100,70,50,40,35,30,27,24):
    eps=1/(D-2.0)
    S=Series(M,J,eps,scale=lam,c0const=True)
    if v is None:
        w,a,s=Sinf.blocks(vinf); v=S.pack(np.array([w]),None,np.concatenate([a,np.zeros((1,S.Mo))])[None],s[None])[0]
    v,r,h=S.newton(v,verbose=False)
    d=2*np.pi/v[0]
    print("M%d J%d c0=1 D %3d Delta %.13f  theirs %s  diff %s  nit %d step %.0e"%(M,J,D,d,theirs.get(D),("%.1e"%(d-theirs[D])) if D in theirs else "-",len(h),h[-1][1]),flush=True)
