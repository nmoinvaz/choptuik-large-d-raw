import sys, math
sys.path.insert(0,'/home/sprite/w364w/solver/proof'); sys.argv=[sys.argv[0]]
import j1_h2_second as J
import numpy as np
from flint import acb, arb, ctx
ctx.prec=320
S=J.build_series("0"); DP=J.derived_polys(S); Mo=J.Model(S["w"])
al=math.pi/2+0.3
best=(0,None)
for r in (1e-4,5e-4,1e-3,2e-3,2.7e-3):
    row=[]
    for th in np.linspace(0,al,9):
        z=r*complex(math.cos(th),math.sin(th)); zb=acb(repr(z.real),repr(z.imag))
        st=J.state_at(S,DP,zb,0.0); f=J.forcing(Mo,st,1e-30)
        m=f["RPhi"].max(); row.append(round(float(m),1))
        if m>best[0]: best=(m,(r,th))
    print(r,row)
print("best",best)
