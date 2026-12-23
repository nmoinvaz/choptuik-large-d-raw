import sys, json, math, time
sys.argv=["x"]
sys.path.insert(0,"/home/sprite/w366r/solver/proof")
import b5_bounds as BB
from flint import arb, ctx
d=json.load(open("/home/sprite/w366r/solver/proof/b5_jump_flow_u0.0085.json"))["delta"]
res={}
for Z in (0.002, 0.002/math.cos(0.3)*(1+1e-9)):
    t=time.time()
    sm=BB.run(kappa=0.3, Z=Z, rp="0.14", k=12, box=("1.2e-9","1.2e-9"), n0exp=84.0, gamma=0.3, kappa1=0.6, rhoW=arb("1e6"), verbose=False)
    ss=sm["supersolution"]
    ok=bool(sm.get("ok")) and all(ss[t_]["ok"] for t_ in ("forcing","unit_P","unit_F","unit_C","unit_v","data"))
    x={c: float(ss["forcing"]["x"][c]) + sum(d[b]*float(ss[f"unit_{b}"]["x"][c]) for b in "PFCv") for c in ss["forcing"]["x"]}
    print("Z",Z,"ok",ok,"lam",sm.get("lam"),"R_phi",sm["R_phi"],"time",round(time.time()-t))
    print({k:round(v,4) for k,v in x.items()})
    res[Z]=(ok,x)
a,b=list(res.values())
print("max rel change", max(abs(b[1][c]/a[1][c]-1) for c in a[1]))
