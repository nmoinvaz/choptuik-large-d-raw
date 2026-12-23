import sys
sys.path.insert(0,"/home/sprite/w366n/solver/proof")
sys.argv=[sys.argv[0]]
import b1_ustar_M_second as B
from b1_ustar_M_second import *
rep=B.load_rep(None)
fails=[]
for ch in "AC":
    par=B.chain_params(ch); L0=par["L0"]; eps0=(-L0).exp(); eb=acb(arb(eps0/2,eps0/2))
    sl=B.build_slabs(par,0.05,6,rep,rep["w"],eb,fails)
    n0=L0.exp()
    for label,A,s in (("unit weights, all exponents 0",{"F":0,"P":0,"C":0,"v":0},(1,1,1)),("P,C proportional to rho, s=1",{"F":0,"P":1,"C":1,"v":1},(1,1,1))):
        B.Weights.A=A
        wt=B.Weights(*s)
        G=arb(0)
        for ta,tb,cells in sl:
            best=None
            for sg in (1,0):
                if sg==1 and not bool(arb(ta).cos()>arb("0.05")): continue
                e=B.eval_slab(cells,par,wt,sg,n0)
                if best is None or float(e["ratio"].upper())<float(best["ratio"].upper()): best=e
            G=max(G,best["G"]+best["S"],key=float)
        print(ch,label,"G =",float(G.upper()))
