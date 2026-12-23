import sys, time, math, json
sys.path.insert(0,'/home/sprite/w364w/solver/proof'); sys.argv=[sys.argv[0],'--M=1']
import j1_h2_second as J
import numpy as np
from flint import acb, ctx, arb
ctx.prec=320
print("M",J.M,J.ODD,J.EVEN,J.RPS)
S=J.build_series("0"); DP=J.derived_polys(S); Mo=J.Model(S["w"])
print("N",S["N"],"rho",float(S["rho"]))
b0=J.b5_at(Mo,S,DP,0.0020935)
print("B5 M=1: Perron",b0["rho"],b0["ok"],"x",b0["x"])
cache={}
t=0.0092
r=J.run_target(Mo,S,DP,t,J.anchor_of(b0["x"]),b0["lj"],c=0.03,cache=cache)
print(r["c"],r["ratio_D"],r["in_D"],"xP",r["xP"],"xF",r["xF"],"xC",r["xC"],"E_vol",r["E_vol"])
