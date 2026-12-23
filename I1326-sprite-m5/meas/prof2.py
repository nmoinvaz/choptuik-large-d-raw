import sys, time
sys.path.insert(0,'.')
import growth_mp as GM, growth_count as G
from flint import acb, ctx
ctx.prec=128
M=1
x=G.zero_x(M); g=G.Growth(x,M,0.2)
mj=GM.MPJets(M,[repr(v) for v in x],g.nus)
cols=GM.identity_cols(g.nus, acb(0.6,0.3))
xi0=acb(0.06,0.04)
Y0,Y1=mj.series(xi0,cols,J=60,stop=False)
t=time.time()
T=mj.taylor(xi0,Y0,Y1,[c[0] for c in cols],30)
print('taylor p30',time.time()-t)
import numpy as np
for H in T[0]+T[1]:
    print([float(max(abs(a) for a in H[n])) for n in (0,1,5,10,20,29,30)])
