import sys, random, time
sys.path.insert(0,'/home/sprite/w364w/solver/proof'); sys.argv=[sys.argv[0]]
import j1_h2_second as J
import b5_system as BS
import mpmath as mp
from flint import acb, arb, ctx
ctx.prec=320
BS.set_M(3); mp.mp.dps=90
S=J.build_series("0"); DP=J.derived_polys(S)
Mo=J.Model(S["w"])
import math
al=math.pi/2+0.3
z0=0.003*complex(math.cos(al),math.sin(al))
zb=acb(arb(z0.real,0), arb(z0.imag,0)); zb=acb(repr(z0.real),repr(z0.imag))
st=J.state_at(S,DP,zb,0.0)
print("state ok", st["rmax"])
t=time.time()
g=J.jac_blocks(Mo,st); print("jac time", time.time()-t)
for k in ("FP","FF","FC","CP","CC","Cv"): print(k, g[k].max())
t=time.time(); f=J.forcing(Mo,st,1e-40/0.003); print("forcing time", time.time()-t)
print("R_Phi",f["RPhi"],"R_C",f["RC"],"T_F",f["TF"])
# oracle: state as mp numbers
def tomp(a): return {k:mp.mpc(a[i,0].real.str(60,radius=False), a[i,0].imag.str(60,radius=False)) for i,k in enumerate(J.ODD)}
def tomp_e(a): return {k:mp.mpc(a[i,0].real.str(60,radius=False), a[i,0].imag.str(60,radius=False)) for i,k in enumerate(J.EVEN)}
P=tomp(st["P"]);Phi=tomp(st["Phi"]);C=tomp_e(st["Cc"])
zz=mp.mpc(repr(z0.real),repr(z0.imag))
w=mp.mpf(S["w"].real.str(60,radius=False))
eps=mp.mpf('1e-40')
mod=BS.Model(w,eps)
vt0={k:mp.mpc(0) for k in BS.EVEN}
dP,dPhi,dC,dvt=mod.f_eps(zz,P,Phi,C,vt0)
mod0=BS.Model(w,mp.mpf(0))
dP0,dPhi0,dC0,G0=mod0.f_0(zz,P,Phi,C,vt0)
for i,k in enumerate(J.ODD):
    rphi=(dPhi[k]-dPhi0[k])*zz/eps
    print("mu",k,"oracle |z r/eps|", mp.nstr(abs(rphi),8), " mine", f["RPhi"][i])
# T_F oracle: zXi = z*(vt' - principal) at vt=0 : vt' = Xi
for i,k in enumerate(J.EVEN):
    print("nu",k,"oracle |z Xi|", mp.nstr(abs(dvt[k]*zz),8), "mine", f["TF"][i], "R_C oracle", mp.nstr(abs(dC0[k]),8), f["RC"][i])
# G0 vs oracle
zG0,Crow=g["_val"]
for i,k in enumerate(J.ODD):
    print("zG0",k, mp.nstr(abs(zz*G0[k]-mp.mpc(zG0.v[i,0].real.str(40,radius=False),zG0.v[i,0].imag.str(40,radius=False))),5))
print("--- Jacobian vs central differences of the oracle")
h=mp.mpf('1e-30')
def G0z(P,Phi,C,vt):
    _,_,dC_,G0_=mod0.f_0(zz,P,Phi,C,vt)
    return [zz*G0_[k] for k in J.ODD], [dC_[k] for k in J.EVEN]
worst=0
import itertools
for blk,(vars_,idx) in {"FP":("P",J.ODD),"FF":("Phi",J.ODD),"FC":("C",J.EVEN)}.items():
    for j,kj in enumerate(idx):
        P1,Phi1,C1=dict(P),dict(Phi),dict(C)
        P2,Phi2,C2=dict(P),dict(Phi),dict(C)
        tgt1={"P":P1,"Phi":Phi1,"C":C1}[vars_]; tgt2={"P":P2,"Phi":Phi2,"C":C2}[vars_]
        sc = abs(zz) if vars_=="Phi" else 1
        tgt1[kj]+=h; tgt2[kj]-=h
        a,_=G0z(P1,Phi1,C1,vt0); b,_=G0z(P2,Phi2,C2,vt0)
        for i,ki in enumerate(J.ODD):
            d=abs((a[i]-b[i])/(2*h))
            worst=max(worst, abs(d-g[blk][i,j])/ (g[blk][i,j]+1e-9) if g[blk][i,j]>1e-6 else 0)
            if d>g[blk][i,j]*(1+1e-9)+1e-12: print("VIOLATION",blk,i,j,d,g[blk][i,j])
print("max rel excess (should be tiny positive/zero):", worst)
