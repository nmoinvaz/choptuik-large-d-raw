import sys, math
sys.path.insert(0,'/home/sprite/w364w/solver/proof'); sys.argv=[sys.argv[0]]
import j1_h2_second as J
import b5_system as BS
import mpmath as mp
from flint import acb, arb, ctx
ctx.prec=500
mp.mp.dps=150
BS.set_M(3)
S=J.build_series("0"); DP=J.derived_polys(S); Mo=J.Model(S["w"])
al=math.pi/2+0.3
for r in (1e-3,1e-5,1e-7):
    zc=r*complex(math.cos(al),math.sin(al))
    zb=acb(repr(zc.real),repr(zc.imag))
    st=J.state_at(S,DP,zb,0.0)
    f=J.forcing(Mo,st,1e-60/r)
    conv=lambda a,idx:{k:mp.mpc(a[i,0].real.str(80,radius=False),a[i,0].imag.str(80,radius=False)) for i,k in enumerate(idx)}
    P,Phi,C=conv(st["P"],J.ODD),conv(st["Phi"],J.ODD),conv(st["Cc"],J.EVEN)
    zz=mp.mpc(repr(zc.real),repr(zc.imag)); w=mp.mpf(S["w"].real.str(80,radius=False))
    vt0={k:mp.mpc(0) for k in J.EVEN}
    m1=BS.Model(w,mp.mpf("1e-60")); m0=BS.Model(w,mp.mpf(0))
    a=m1.f_eps(zz,P,Phi,C,vt0)[1]; b=m0.f_0(zz,P,Phi,C,vt0)[1]
    ora=[float(abs((a[k]-b[k])*zz/mp.mpf("1e-60"))) for k in J.ODD]
    print("r",r,"mine",[round(x,4) for x in f["RPhi"]],"oracle",[round(x,4) for x in ora])
sec=J.sector_sups(Mo,S,DP,0.0027,0.3)
print("sector Z=0.0027 RPhi",sec["RPhi"],"max",sec["RPhi"].max())
