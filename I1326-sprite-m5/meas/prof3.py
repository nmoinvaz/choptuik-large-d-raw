import sys, time
sys.path.insert(0,'.'); sys.path.insert(0,'../inner_stokes')
import growth_mp as GM, growth_count as G
import inner_mp as IM
import mpmath as mp
from flint import acb, ctx
ctx.prec=128; mp.mp.dps=38
M=1
x=G.zero_x(M); g=G.Growth(x,M,0.2)
mj=GM.MPJets(M,[repr(v) for v in x],g.nus)
cols=GM.identity_cols(g.nus, acb(0.6,0.3))
xi0=acb(0.06,0.04)
Y0,Y1=mj.series(xi0,cols,J=60,stop=False)
T=mj.taylor(xi0,Y0,Y1,[c[0] for c in cols],12)
# inner_mp background
w=IM.W0()*mp.mpf(repr(x[1]))
Fh=IM.Fh_from([mp.mpf(v) for v in x],M) if False else None
Fh=IM.Fh_from([mp.mpf(repr(v)) for v in x],M)
im=IM.InnerMP(M,w,Fh)
L=M+2
def tomp(sp,flat):
    v=[mp.mpc(0)]*(2*L+1)
    for r,k in enumerate(sp.ks):
        v[k+L]=mp.mpc(mp.mpf(flat[r].real.str(40,radius=False)),mp.mpf(flat[r].imag.str(40,radius=False)))
    return v
xc=mp.mpc(mp.mpf(xi0.real.str(40,radius=False)),mp.mpf(xi0.imag.str(40,radius=False)))
Y=(tomp(mj.O,Y0[0]),tomp(mj.O,Y0[1]),tomp(mj.E,Y0[2]))
d,s,c=im.taylor(xc,Y,12)
for n in (0,1,2,3,6,12):
    mine=T[0][0][n]
    print(n,max(abs(complex(mine[i]-acb(str(d[n][k+L].real),str(d[n][k+L].imag))))/abs(complex(mine[i])) for i,k in enumerate(mj.O.ks)))
print(mj.w, w)
print(T[0][0][1][0].str(30), d[1][1+L-2] if False else '')
k0=mj.O.ks[0]
print(d[1][k0+L])
print(Fh, mj.Fh)
