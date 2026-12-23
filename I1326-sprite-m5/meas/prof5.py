import sys, time, math
sys.path.insert(0,'.')
import growth_mp as GM, growth_count as G
from flint import acb, ctx, arb
ctx.prec=128
M=1
x=G.zero_x(M); g=G.Growth(x,M,0.2)
mj=GM.MPJets(M,[repr(v) for v in x],g.nus)
cols=GM.identity_cols(g.nus, acb(0.6,0.3))
phi=(arb.pi()/2+GM.DELTA())/2
sd=GM.DELTA().sin()
r0=(sd/(2*((M+1)*mj.w.real*(5*arb.pi()/8)+12))).sqrt()
print('r0',r0)
r0=acb(r0)
u=acb(0,phi).exp()
Y0,Y1=mj.series(r0*u,cols,J=int(1.2/(2*float(r0.real)**2))+40)
print(mj.stats, [float(abs(t)) for t in Y0[0]], [float(abs(t)) for t in Y1[0]][:4])
T=mj.taylor(r0*u,Y0,Y1,[c[0] for c in cols],100)
lg = lambda v: max((float(abs(t).log())/2.3026 if t != 0 else -999 for t in v))
for H in T[0]+T[1]:
    print([round(lg(H[n]),1) for n in (0,1,5,10,20,40,60,80,98,99,100)])
