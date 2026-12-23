import sys, json
sys.path.insert(0,"/home/sprite/w366n/solver/proof")
sys.argv=[sys.argv[0]]
import b1_ustar_M_second as B
from b1_ustar_M_second import *
rep=B.load_rep(None)
res={}
for ch in "ABCD":
    par=B.chain_params(ch); L0=par["L0"]; eps0=(-L0).exp(); eb=acb(arb(eps0/2,eps0/2))
    sl=B.build_slabs(par,0.05,6,rep,rep["w"],eb,[])
    RF=RC=TF=0.0
    for ta,tb,cells in sl:
        for cd in cells:
            rlo=float(cd["rlo"].lower()); e0=float(eps0.upper())
            RF=max(RF,float(cd["force"][2].upper())/(e0*rlo),float(cd["force"][3].upper())/(e0*rlo))
            RC=max(RC,max(float(cd["force"][i].upper()) for i in (4,5,6))/(e0*rlo**2))
            TF=max(TF,max(float(cd["force"][i].upper()) for i in (7,8,9))/rlo)
    r=json.load(open(f"b1_ustar_{ch}_b5_real.json")); r=r[0] if isinstance(r,list) else r
    res[ch]=dict(mine=dict(R_Phi=RF,R_C=RC,T_F=TF),theirs_real_segment=dict(R_Phi=r["R_phi"],R_C=r["R_C"],T_F=r["TF"]))
    print(ch,res[ch])
json.dump(res,open("/home/sprite/out366n/cmp4.json","w"))
