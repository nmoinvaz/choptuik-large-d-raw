import sys, json
sys.argv=['x']
sys.path.insert(0,'CHECKOUT/solver/proof')
import implosion_r_enclose as m
from flint import ctx, arb
from fractions import Fraction
ctx.prec=1024
cen=json.load(open('SPRITE_OUT/runs/orig_centre.json'))
class A: pass
a=A(); a.u_m="28/5"; a.nt_s=600; a.nt_0=500; a.theta_s="100"; a.theta_0="1"; a.prec=1024
P=m.Par(a); model=m.Model(); u=m.ar(P.u_m)
rc=arb(cen["r"]).mid(); sc=arb(cen["s"]).mid(); w=arb("1e-14"); Rs=m.ar(Fraction(cen["rs"]))
Zr, Zs = arb(rc,w), arb(sc,w)
m1X,m0X,_=m.build_pair(model,m.D(Zr,1),P,Rs,False)
gX=m.G0(m1X,m0X,u,Zs); JZ=m.jac(*gX)
m1,m0,_=m.build_pair(model,m.D(rc,1),P,Rs,False)
gc=m.G0(m1,m0,u,sc); Jc=m.jac(*gc)
print("rad(JZ) entries:", [JZ[i,j].rad().str(3) for i in range(2) for j in range(2)])
worst=0
for dr in (w,-w):
    for ds in (w,-w):
        mm1,mm0,_=m.build_pair(model,m.D(rc+dr,1),P,Rs,False)
        g=m.G0(mm1,mm0,u,sc+ds); J=m.jac(*g)
        print("corner",dr.str(2,radius=False),ds.str(2,radius=False),"|J(corner)-Jc| :", [m.up(J[i,j]-Jc[i,j]).str(3,radius=False) for i in range(2) for j in range(2)])
        # contained in JZ?  and in the mutant JZ' = Jc + 0.1 (JZ - Jc)?
        inJZ=all(bool(JZ[i,j].contains(J[i,j].mid())) for i in range(2) for j in range(2))
        JZp=Jc+(JZ-Jc)*arb(1)/10
        inJZp=all(bool(JZp[i,j].contains(J[i,j].mid())) for i in range(2) for j in range(2))
        print("   corner Jacobian inside JZ:", inJZ, " inside the m19 mutant JZ':", inJZp)
