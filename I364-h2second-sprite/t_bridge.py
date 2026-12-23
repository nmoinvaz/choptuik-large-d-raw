import sys, time, math, pickle
sys.path.insert(0,'/home/sprite/w364w/solver/proof'); sys.argv=[sys.argv[0]]
import j1_h2_second as J
import numpy as np
from flint import acb, ctx, arb
ctx.prec=320
S=J.build_series("1e-9"); DP=J.derived_polys(S); Mo=J.Model(S["w"])
LS=J.label_setup(Mo,S,DP)
print("mu",[m.str(8) for m in LS["mu"]],"delta",LS["delta"].str(5))
Za=0.0027
sec=J.sector_sups(Mo,S,DP,Za,0.3)
G,GX=J.ell_const(Mo,S,DP,sec["_zbs"][:20]); lj=4*G*J.tau0()/(J.Cfg.rho*J.Cfg.tau1)
x,rho,ok=J.b5_start(Za,0.3,sec,(G,GX),2*GX/J.Cfg.rho)
print("B5 at Z",Za,"Perron",rho,"ok",ok)
anc=dict(P=x[:4],F=x[4:8],C=x[8:13],v=x[13:])
s0=Za*math.cos(0.3)
t=time.time()
reach,okall,worst=J.bridge_reach(Mo,S,DP,LS,anc,s0,0.00855,1e-12,lj,0,wcell=0.004)
print("bridge from B5 anchor s0=%.5f: reach %.6f ok_all %s time %.1f"%(s0,reach,okall,time.time()-t))
print(worst[-3:])
