import sys, time, math, cProfile, pstats
sys.path.insert(0,'.')
import growth_mp as GM, growth_count as G
from flint import acb, ctx, arb
ctx.prec=128
M=3
x=G.zero_x(M); g=G.Growth(x,M,0.2)
mj=GM.MPJets(M,[repr(v) for v in x],g.nus)
cols=GM.identity_cols(g.nus, acb(0.6,0.3))
pr=cProfile.Profile(); pr.enable()
t=time.time()
Y0,Y1=mj.series(acb(0.05,0.07),cols,J=40)
T=mj.taylor(acb(0.1,0.15),Y0,Y1,[c[0] for c in cols],100)
print('time',time.time()-t)
pr.disable()
pstats.Stats(pr).sort_stats('tottime').print_stats(10)
