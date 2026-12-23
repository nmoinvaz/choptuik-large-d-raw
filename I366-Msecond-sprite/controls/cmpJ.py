import sys
sys.path.insert(0,"/home/sprite/w366n/solver/proof")
sys.argv=[sys.argv[0]]
import b1_ustar_M_second as B
from b1_ustar_M_second import *
rep=B.load_rep(None)
res={}
for ch in "AC":
    par=B.chain_params(ch); L0=par["L0"]; eps0=(-L0).exp(); eb=acb(arb(eps0/2,eps0/2))
    fails=[]
    sl=B.build_slabs(par,0.05,6,rep,rep["w"],eb,fails)
    idx={"P":[0,1],"F":[2,3],"C":[4,5,6],"v":[7,8,9]}
    best={}
    for ta,tb,cells in sl:
        for cd in cells:
            rlo=float(cd["rlo"].lower())
            for (a,b) in (("F","P"),("F","C"),("F","F"),("C","P"),("C","C"),("C","v"),("F","v")):
                m=0
                for i in idx[a]:
                    s=sum(float(cd["Kabs"][i][j].upper()) for j in idx[b] if j!=i)
                    if a==b:  # include the nonstiff diagonal modulus
                        s+=abs(float(cd["dre"][i].upper()))
                    m=max(m,s)
                # their J is sup|d(zG0)/dY| = K/rho for the F rows, d(C')/dY = K/rho^2 for the C rows
                m = m/rlo if a=="F" else m/rlo**2
                best[(a,b)]=max(best.get((a,b),0),m)
    print(ch,{k:round(v,3) for k,v in best.items()})
