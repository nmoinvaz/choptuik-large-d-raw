import sys
sys.path.insert(0,"/home/sprite/w366n/solver/proof")
sys.argv=[sys.argv[0]]
import b1_ustar_M_second as B
from b1_ustar_M_second import *
rep=B.load_rep("/home/sprite/out366n/inner_rep.json")
for ch in "AC":
    par=B.chain_params(ch); L0=par["L0"]; eps0=(-L0).exp(); eb=acb(arb(eps0/2,eps0/2))
    fails=[]
    sl=B.build_slabs(par,0.1,4,rep,rep["w"],eb,fails)
    names={"P":[0,1],"F":[2,3],"C":[4,5,6],"v":[7,8,9]}
    out={}
    for ta,tb,cells in sl:
        for cd in cells:
            for a,ia in names.items():
                for b,ib in names.items():
                    m=max(float(cd["Kabs"][i][j].upper()) for i in ia for j in ib if i!=j)
                    out[(a,b)]=max(out.get((a,b),0),m)
            for a,ia in names.items():
                m=max(abs(float(cd["dre"][i].upper())) for i in ia)
                out[(a,"diag")]=max(out.get((a,"diag"),0),m)
            for a,ia in names.items():
                m=max(float(cd["force"][i].upper()) for i in ia)
                out[(a,"force/eps0")]=max(out.get((a,"force/eps0"),0),m/float(eps0.upper()))
    print(ch, "max over cells of |K_ab| (row a, col b), a!=b entries; diag = Re(e^-i th (K_jj - stiff)); force = |z^2 r|/eps")
    for k,v in sorted(out.items()): print("  ",k,"%.3g"%v)
