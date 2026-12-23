import sys, time, math, json
sys.path.insert(0,'/home/sprite/w364w/solver/proof'); sys.argv=[sys.argv[0]]
import j1_h2_second as J
import numpy as np
from flint import acb, ctx, arb
ctx.prec=320
S=J.build_series("1e-9"); DP=J.derived_polys(S); Mo=J.Model(S["w"])
Z0=0.0020936
sec=J.sector_sups(Mo,S,DP,Z0,0.3)
G,GX=J.ell_const(Mo,S,DP,sec["_zbs"][:20]); lj=4*G*J.tau0()/(J.Cfg.rho*J.Cfg.tau1)
x,rho,ok=J.b5_start(Z0,0.3,sec,(G,GX),2*GX/J.Cfg.rho)
x0=dict(P=x[:4],F=x[4:8],C=x[8:13],v=x[13:])
cache={}
res=[]
for t in (0.0045,0.006,0.0072,0.0081,0.00855):
    t1=time.time()
    r=J.run_target(Mo,S,DP,t,x0,lj,cache=cache)
    print("t=%.5f c=%.4f ratioD=%.4f inD=%s cells=%d  E_vol=%.2f  sum x_Phi=%.4g  xP=%.3g xC=%.3g  env=%.3g  (%.0fs)"%(t,r["c"],r["ratio_D"],r["in_D"],r["ncell"],r["E_vol"],r["sumF"],max(r["xP"]),max(r["xC"]),r["env"],time.time()-t1),flush=True)
    res.append(r)
json.dump(res,open('/home/sprite/out364w/run1.json','w'),indent=1)
