import sys, time
sys.path.insert(0,'/home/sprite/w364w/solver/proof'); sys.argv=[sys.argv[0]]
import j1_h2_second as J
from flint import acb, ctx
ctx.prec=320
S=J.build_series("1e-9"); DP=J.derived_polys(S); Mo=J.Model(S["w"])
t=time.time()
sec=J.sector_sups(Mo,S,DP,0.0020936,0.3)
print("time",time.time()-t, "ratio D", sec["ratio_D"])
for k in ("FP","FF","FC","CP","CC","Cv"): print(k, round(sec[k].max(),3))
print("RPhi",sec["RPhi"],"RC",sec["RC"],"TF",sec["TF"])
t=time.time(); G,GX=J.ell_const(Mo,S,DP,sec["_zbs"][:20]); print("G",G,"GX",GX,time.time()-t)
x,rho,ok=J.b5_start(0.0020936,0.3,sec,(G,GX),2*GX/J.Cfg.rho)
print("Perron",rho,"ok",ok)
print("x_P",x[:4],"x_F",x[4:8],"x_C",x[8:13],"x_v",x[13:])
print("sum x_Phi", x[4:8].sum())
