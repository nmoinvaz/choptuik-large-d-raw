import sys; sys.path.insert(0,"/home/sprite/w361cs/solver/inner_conv")
import numpy as np
from series_second import *
x0=[5.00361635360983814638323,1.40365149206048699560106,0.40253518874339583225519,0.00767167507625360237554]
F=[x0[0],x0[2],x0[3]]
for lam in (0.17,):
  for J in (70,80,90,100,110,120):
    S=Series(3,J,scale=lam); v=S.forward(F,x0[1]*W_INF)
    v,r,h=S.newton(v,verbose=False,maxit=40)
    ww,Fv=S.physical(v)
    print("lam",lam,"J",J,"nit",len(h),"step %.1e"%h[-1][1],"A %.9f wf %.9f"%(Fv[0],ww/W_INF),"dA %.1e dw %.1e"%(Fv[0]-x0[0],ww/W_INF-x0[1]),flush=True)
