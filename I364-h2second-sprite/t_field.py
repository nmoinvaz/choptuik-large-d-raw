import sys, random
sys.path.insert(0,'/home/sprite/w364w/solver/proof')
sys.argv=[sys.argv[0]]
import j1_h2_second as J
import b5_system as BS
import mpmath as mp
from flint import acb, ctx
ctx.prec=320
BS.set_M(3)
mp.mp.dps=50
rnd=random.Random(5)
def rc(s=1.0): return mp.mpc(rnd.uniform(-s,s), rnd.uniform(-s,s))
w=mp.mpf('3.8817730')
z=mp.mpc('0.004','0.003')
eps=mp.mpf('1e-3')
P={m:rc(0.3) for m in BS.ODD}; Phi={m:rc(0.02) for m in BS.ODD}
C={k:(1+rc(0.01) if k==0 else rc(0.01)) for k in BS.EVEN}; vt={k:rc(0.1) for k in BS.EVEN}
mod=BS.Model(w,eps)
dP,dPhi,dC,dvt=mod.f_eps(z,P,Phi,C,vt)
Mo=J.Model(acb(str(w)))
def col(d,idx): 
    a=J.zeros(len(idx),1)
    for i,k in enumerate(idx): a[i,0]=acb(mp.nstr(mp.mpc(d[k]).real,45), mp.nstr(mp.mpc(d[k]).imag,45))
    return J.AD(a)
zz=acb(float(z.real),float(z.imag))
# use exact decimal conversion for z
zz=acb(mp.nstr(z.real,40),mp.nstr(z.imag,40))
Pz,Phiz,Cz,Xi,Q=J.field_exact(Mo,zz,J.AD(J.zeros(1,1)+acb(mp.nstr(eps,40))),col(P,J.ODD),col(Phi,J.ODD),col(C,J.EVEN),col(vt,J.EVEN))
def cmp(name,a,d,idx):
    m=0
    for i,k in enumerate(idx):
        m=max(m,float(abs(mp.mpc(a.v[i,0].real.str(50,radius=False), a.v[i,0].imag.str(50,radius=False))-mp.mpc(d[k]))/(abs(mp.mpc(d[k]))+1e-30)))
    print(name,'max rel diff',m)
cmp('P',Pz,dP,J.ODD); cmp('Phi',Phiz,dPhi,J.ODD); cmp('C',Cz,dC,J.EVEN)
# vt total
epsa=acb(mp.nstr(eps,40))
tot=J.AD(Xi.v - (vt_:=col(vt,J.EVEN).v)*(1+epsa)/(2*epsa*zz))
cmp('vt',tot,dvt,J.EVEN)
