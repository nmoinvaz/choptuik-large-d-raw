import sys; sys.path.insert(0,"/home/sprite/w361cs/solver/inner_conv")
import numpy as np
from series_second import *
J=int(sys.argv[1]); Ds=[float(q) for q in sys.argv[2].split(",")]; Ms=[int(q) for q in sys.argv[3].split(",")]
for M in Ms:
    Sinf,vinf,_=inf_at_J(M,J,"/home/sprite/out361cs/states/inf_M%d_J46.npy"%M,lam=0.2646)
    S=None
    for D in Ds:
        eps=1/(D-2)
        if S is None:
            S,v=lift(Sinf,vinf,eps)
        else:
            S=Series(M,J,eps,scale=0.2646)
        v,r,h=S.newton(v,verbose=False)
        w,g0,a,s=S.unpack(v[None,:])
        S2=Series(M,J,eps,scale=0.2646,c0const=True)
        v2=S2.pack(np.array([w[0]]),None,a,s)[0]
        v2,r2,h2=S2.newton(v2,verbose=False)
        print("M",M,"J",J,"D",D,"physical %.14f  c0=1: %.14f  diff %.2e  (nit %d %d)"%(2*np.pi/v[0],2*np.pi/v2[0],2*np.pi/v2[0]-2*np.pi/v[0],len(h),len(h2)),flush=True)
