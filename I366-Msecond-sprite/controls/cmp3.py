import sys, json
sys.path.insert(0,"/home/sprite/w366n/solver/proof")
sys.argv=[sys.argv[0]]
import b1_ustar_M_second as B
from b1_ustar_M_second import *
rep=B.load_rep(None)
out={}
for ch in "ABCD":
    par=B.chain_params(ch); L0=par["L0"]; eps0=(-L0).exp(); eb=acb(arb(eps0/2,eps0/2))
    sl=B.build_slabs(par,0.05,6,rep,rep["w"],eb,[])
    idx={"P":[0,1],"F":[2,3],"C":[4,5,6],"v":[7,8,9]}
    best={}
    for ta,tb,cells in sl:
        for cd in cells:
            rlo=float(cd["rlo"].lower())
            for (a,b) in (("F","P"),("F","C"),("F","F"),("F","v"),("C","P"),("C","C"),("C","v")):
                m=0
                for i in idx[a]:
                    for j in idx[b]:
                        v=float(cd["Kabs"][i][j].upper()) if i!=j else abs(float(cd["dre"][i].upper()))
                        m=max(m,v)
                m = m/rlo if a=="F" else m/rlo**2
                best[a+b]=max(best.get(a+b,0),m)
    out[ch]={k:round(v,2) for k,v in best.items()}
    print(ch,out[ch])
json.dump(out,open("/home/sprite/out366n/cmp3.json","w"))
