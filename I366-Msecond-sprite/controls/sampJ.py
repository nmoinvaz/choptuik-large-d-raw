import sys, random
sys.path.insert(0,"/home/sprite/w366n/solver/proof")
sys.argv=[sys.argv[0]]
import b1_ustar_M_second as B
from b1_ustar_M_second import *
rep=B.load_rep(None)
rnd=random.Random(5)
w=rep["w"]; wm=acb(w.real.mid(),w.imag.mid())
mid=lambda x: acb(x.real.mid(),x.imag.mid())
eps=acb(arb(-65).exp()/2)
best={"FP":0,"FC":0,"FF":0,"CC":0,"CP":0}
import math
for it in range(400):
    th=rnd.uniform(0,1.87); 
    rho=rnd.uniform(0.0085,0.0130*math.exp(-0.2*th)*0.99)
    z=acb(arb(rho*math.cos(th)),arb(rho*math.sin(th)))
    P,Phi,C,Q=inner_state(rep,z,arb(rho))
    def corner(r): 
        ph=2*math.pi*rnd.random()
        return acb(arb(r*math.cos(ph)),arb(r*math.sin(ph)))
    st=({m:mid(P[m])+corner(0.1) for m in ODD},{m:mid(Phi[m])+corner(rho*1.0) for m in ODD},{k:mid(C[k])+corner(0.005) for k in EVEN},{k:corner(0.1) for k in EVEN})
    val,K,Ke=jac_eval(z,st,eps,wm,False)
    Kn=[[abs(complex(float(x.real.mid()),float(x.imag.mid()))) for x in r] for r in K]
    def rs(rows,cols,den):
        return max(sum(Kn[i][j] for j in cols if j!=i) for i in rows)/den
    best["FP"]=max(best["FP"],rs([2,3],[0,1],rho)); best["FC"]=max(best["FC"],rs([2,3],[4,5,6],rho))
    best["FF"]=max(best["FF"],max(sum(Kn[i][j] for j in [2,3] if j!=i)+abs(complex(float(K[i][i].real.mid()),float(K[i][i].imag.mid()))-0.5) for i in [2,3])/rho)
    best["CC"]=max(best["CC"],rs([4,5,6],[4,5,6],rho**2)); best["CP"]=max(best["CP"],rs([4,5,6],[0,1],rho**2))
print({k:round(v,3) for k,v in best.items()})
