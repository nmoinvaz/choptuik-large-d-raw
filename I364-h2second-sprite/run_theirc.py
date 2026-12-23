import sys, json, math
sys.path.insert(0,'/home/sprite/w364w/solver/proof'); sys.argv=[sys.argv[0]]
import j1_h2_second as J
from flint import ctx
ctx.prec=320
S,DP,Mo,LS=J.prepare("1e-9")
b0=J.b5_at(Mo,S,DP,J.Cfg.z0/math.cos(J.Cfg.kappa)*(1+1e-6))
cache={}
rows=[]
for t,c in ((0.0045,0.01),(0.006,0.061154),(0.0072,0.167237),(0.0081,0.233866),(0.00855,0.233866),(0.003,0.01),(0.0036,0.01),(0.0055,0.013984)):
    r=J.run_target(Mo,S,DP,t,J.anchor_of(b0["x"]),b0["lj"],c=c,cache=cache)
    r={k:v for k,v in r.items() if not k.startswith('_')}
    rows.append(r)
    print(t,c,"ratioD %.4f"%r["ratio_D"],"E %.3f"%r["E_vol"],"sum %.4g"%r["sumF"],"xP %.4g"%max(r["xP"]),"xPhi %.4g"%max(r["xF"]),"xC %.4g"%max(r["xC"]),"xv %.4g"%max(r["xv"]),flush=True)
json.dump(rows,open('/home/sprite/out364w/theirc.json','w'),indent=1,default=float)
print("b5 x_Phi", b0["x"][4:8], "x_P", b0["x"][:4], "x_C", b0["x"][8:13], "x_v", b0["x"][13:])
