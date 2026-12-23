import sys, time, math
sys.path.insert(0,'/home/sprite/w364w/solver/proof'); sys.argv=[sys.argv[0]]
import j1_h2_second as J
import numpy as np
from flint import acb, ctx, arb
ctx.prec=320
S=J.build_series("1e-9"); DP=J.derived_polys(S); Mo=J.Model(S["w"])
sec=J.sector_sups(Mo,S,DP,0.0020936,0.3)
G,GX=J.ell_const(Mo,S,DP,sec["_zbs"][:20])
lj=4*G*J.tau0()/(J.Cfg.rho*J.Cfg.tau1)
x,rho,ok=J.b5_start(0.0020936,0.3,sec,(G,GX),2*GX/J.Cfg.rho)
x0=dict(P=x[:4],F=x[4:8],C=x[8:13],v=x[13:])
t0=0.0045; c=float(sys.argv[1]) if len(sys.argv)>1 else 0.01
for t,c in ((0.0045,0.01),):
    t1=time.time()
    cells=J.path_cells(t,c)
    print("cells",len(cells),"all in D",all(cl["ok"] for cl in cells),"max ratio",max(cl["ratio"] for cl in cells), time.time()-t1)
    consts=[J.cell_consts(Mo,S,DP,cl["zb"]) for cl in cells]
    print("consts",time.time()-t1)
    out=J.march(cells,consts,x0,lj)
    y=out[-1]
    print("time",time.time()-t1)
    xP=[float(v.upper()) for v in y[:4]]; yF=[float(v.upper()) for v in y[4:8]]; xC=[float(v.upper()) for v in y[8:13]]
    print("x_P",xP,"x_F",[v/t for v in yF],"x_C",xC)
    print("sum x_Phi",sum(v/t for v in yF))
    outh=J.march(cells,consts,dict(P=np.ones(4),F=np.ones(4),C=np.ones(5),v=np.ones(5)),lj,forcing=False,hom=True)
    yh=outh[-1]
    xs=[float(v.upper()) for v in yh[:4]]+[float(yh[4+i].upper())/t for i in range(4)]+[float(v.upper()) for v in yh[8:13]]
    print("E_vol", math.log(max(xs)))
