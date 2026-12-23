import sys
sys.path.insert(0,'/home/sprite/w364w/solver/proof'); sys.argv=[sys.argv[0]]
import j1_h2_second as J
import numpy as np
from flint import ctx
ctx.prec=320
S,DP,Mo,LS=J.prepare("1e-9")
Va,Vi=J.absmat(LS["V"]),J.absmat(LS["Vi"])
n=lambda A: float(np.max(A.sum(axis=1)))
print("norm V",n(Va),"norm Vinv",n(Vi),"product",n(Va)*n(Vi))
ev=LS["ev"]
gaps=[float(abs(ev[i]-ev[j]).lower()) for i in range(4) for j in range(i)]
print("min gap",min(gaps))
print("delta",LS["delta"].str(8))
print("eigenvalues",[e.str(8) for e in ev])
