import sys, random, math
sys.path.insert(0,"/home/sprite/w366n/solver/proof")
argv=sys.argv; sys.argv=[argv[0]]
import b1_ustar_M_second as B
from b1_ustar_M_second import *
import b5_bounds as BB
rep=B.load_rep(None)
dp=BB.derived_polys(rep)
o=BB.acb_ops(rep["w"])
w=rep["w"]; wm=acb(w.real.mid(),w.imag.mid())
mid=lambda x: acb(x.real.mid(),x.imag.mid())
eps=acb(arb(-65).exp()/2)
rho,th=0.0086,0.3
z=acb(arb(rho*math.cos(th)),arb(rho*math.sin(th)))
# theirs: cell_jac over a tiny cell + the half-ball padding as in b1_ustar_M_rev.padded
R={"P":arb("0.2"),"F":arb("2"),"C":arb("0.01"),"v":arb("0.2")}
q=BB.cell_inner(rep,dp,z,arb(rho),0)
h={k:v/2 for k,v in R.items()}
q2=dict(q)
q2["P"]={m:v+BB.ball(h["P"]) for m,v in q["P"].items()}
q2["Pt"]={m:v+BB.ball(h["F"]) for m,v in q["Pt"].items()}
q2["C"]={k:v+BB.ball(h["C"]) for k,v in q["C"].items()}
q2["Ct"]={k:v+BB.ball(h["C"]/rho) for k,v in q["Ct"].items()}
J=BB.cell_jac(o,q2)
print("their entries (sup over half ball, d(z G0)/dY):")
for k in sorted(J, key=str):
    if k[0][0]=="F": print("  ",k, "%.3f"%float(J[k].upper()))
# mine: AD over the same state ball, K/rho
P,Phi,C,Q=inner_state(rep,z,arb(rho))
stb=({m:P[m]+ball(0.1) for m in ODD},{m:Phi[m]+ball(rho*1.0) for m in ODD},{k:C[k]+ball(0.005) for k in EVEN},{k:ball(0.1) for k in EVEN})
val,K,Ke=jac_eval(z,stb,eps,w,False)
print("mine K/rho over the same ball:")
names=B.COMPS
for i in (2,3):
    print("  row",names[i],[ (names[j],"%.3f"%(float(abs(K[i][j]).upper())/rho)) for j in range(10) if j!=i])
