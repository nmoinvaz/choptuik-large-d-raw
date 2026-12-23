import sys, time
sys.path.insert(0,'.')
import growth_mp as GM, growth_count as G
from flint import acb, ctx
import cProfile, pstats
ctx.prec=128
M=1
x=G.zero_x(M); g=G.Growth(x,M,0.2)
mj=GM.MPJets(M,[repr(v) for v in x],g.nus)
cols=GM.identity_cols(g.nus, acb(0.6,0.3))
t=time.time()
pr=cProfile.Profile(); pr.enable()
xi0=acb(0.06,0.04)
Y0,Y1=mj.series(xi0,cols,J=60,stop=False)
pr.disable()
print('series60',time.time()-t, mj.stats)
pstats.Stats(pr).sort_stats('cumtime').print_stats(8)
