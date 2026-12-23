import sys, time, math
sys.path.insert(0,'/home/sprite/w364w/solver/proof'); sys.argv=[sys.argv[0]]
import j1_h2_second as J
import numpy as np
from flint import acb, ctx, arb, acb_mat
ctx.prec=320
for box in ("0","1e-9"):
    S=J.build_series(box); DP=J.derived_polys(S); Mo=J.Model(S["w"])
    zb=acb(arb(0,1e-30),arb(0,1e-30))
    st=J.state_at(S,DP,zb,0.0)
    g=J.jac_blocks(Mo,st)
    FF=g["_ball"]["FF"]
    print(box,"FF[0,0]",FF[0,0].str(12))
    G=acb_mat([[FF[i,j] for j in range(4)] for i in range(4)])
    try:
        ev,V=G.eig(right=True)
        print("eig ok", [e.str(10) for e in ev])
        print("V[0,0]",V[0,0].str(10), "radius", float(V[0,0].real.rad()))
    except Exception as e:
        print("eig failed",e)
