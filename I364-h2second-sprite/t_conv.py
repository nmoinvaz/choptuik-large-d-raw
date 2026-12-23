import sys, math
sys.path.insert(0,'/home/sprite/w364w/solver/proof'); sys.argv=[sys.argv[0]]
import j1_h2_second as J
from flint import ctx
ctx.prec=320
S,DP,Mo,LS=J.prepare("1e-9")
b0=J.b5_at(Mo,S,DP,J.Cfg.z0/math.cos(J.Cfg.kappa)*(1+1e-6))
orig=J.path_cells
for w in (0.008,0.004,0.002,0.001):
    J.path_cells=lambda t,c,kappa=None,z0=None,wray=w,dth=w: orig(t,c,kappa,z0,wray,dth)
    r=J.run_target(Mo,S,DP,0.00855,J.anchor_of(b0["x"]),b0["lj"],c=0.233866)
    print("cell width",w,"cells",r["ncell"],"E_vol %.4f"%r["E_vol"],"sum %.5g"%r["sumF"],flush=True)
