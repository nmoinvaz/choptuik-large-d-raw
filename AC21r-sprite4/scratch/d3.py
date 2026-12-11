import sys
sys.argv=['x']
sys.path.insert(0,'REVIEW_CHECKOUT/solver/harmony/implosion')
import sympy as sp, mpmath as mp
import shoot_mp as sh
g,r,W,Z=sp.symbols('g r W Z')
al=(g-1)/2
aW,bW=(1+2*al)/2,(1-al)/2
aZ,bZ=(1-al)/2,(1+2*al)/2
cWw,cWz=(1+al)/2,(1-al)/2
cZw,cZz=(1-al)/2,(1+al)/2
NW=-(r+aW*W+bW*Z)*W+al/2*Z**2
NZ=-(r+aZ*W+bZ*Z)*Z+al/2*W**2
DW=1+cWw*W+cWz*Z; DZ=1+cZw*W+cZz*Z
# P_s: D_Z=0 and N_Z=0
Wsol=sp.solve(DZ,W)[0]
quad=sp.simplify(NZ.subs(W,Wsol))
sols=sp.solve(quad,Z)
print("quadratic in Z:",sp.factor(quad))
# the code's closed form (transcribed from shoot_mp.P_s) as sympy
R1=sp.sqrt(g**2*(r-3)**2-2*g*(3*r**2-6*r+7)+(9*r**2-14*r+9))
W0=(g**2*r+(g+1)*R1-3*g**2-2*g*r+10*g-3*r-3)/(4*(g-1)**2)
Z0=(g**2*r+(g-3)*R1-3*g**2-6*g*r+6*g+9*r-7)/(4*(g-1)**2)
# residuals symbolic -> numeric check at random (g,r) 
import random
random.seed(1)
for _ in range(5):
    gv=sp.Rational(random.randint(11,30),10); rv=sp.Rational(random.randint(100,300),100)
    sub={g:gv,r:rv}
    vals=[sp.N(e.subs(sub).subs({W:W0.subs(sub),Z:Z0.subs(sub)}),30) for e in (NZ,DZ,NW,DW)]
    print(gv,rv,[sp.N(v,3) for v in vals], "R1^2>0:",sp.N(R1.subs(sub)**2,5))
# exact: is (W0,Z0) a root of N_Z & D_Z for symbolic g,r? simplify D_Z
dz=sp.simplify(DZ.subs({W:W0,Z:Z0}))
print("D_Z at closed form, symbolic simplify:",dz)
nz=sp.simplify(sp.expand(NZ.subs({W:W0,Z:Z0})))
print("N_Z at closed form, symbolic simplify:",nz)
# Jacobian at P_s
FW=NW*DZ; FZ=NZ*DW
J=sp.Matrix([[sp.diff(FW,W),sp.diff(FW,Z)],[sp.diff(FZ,W),sp.diff(FZ,Z)]])
Jred=sp.Matrix([[NW*sp.diff(DZ,W),NW*sp.diff(DZ,Z)],[DW*sp.diff(NZ,W),DW*sp.diff(NZ,Z)]])
print("J - Jred at P_s (should vanish given N_Z=D_Z=0): (symbolic check on the relation)")
print(sp.simplify((J-Jred).subs({}).subs({NZ:0})) if False else "see numeric below")
sh.configure("7/5",60,20,60); mp.mp.dps=60
rv=mp.mpf("1.0794043933145569197958924373")
Wn,Zn=sh.P_s(rv)
Jn=sp.Matrix(J.subs({g:sp.Rational(7,5),r:sp.Float(str(rv),60),W:sp.Float(str(Wn),60),Z:sp.Float(str(Zn),60)}))
print(Jn.evalf(15))
tr=Jn.trace(); det=Jn.det()
disc=sp.sqrt(tr**2-4*det)
l1=(tr-disc)/2; l2=(tr+disc)/2
print("eigenvalues:",sp.N(l1,20),sp.N(l2,20),"ratio",sp.N(l2/l1,20))
Jr=Jred.subs({g:sp.Rational(7,5),r:sp.Float(str(rv),60),W:sp.Float(str(Wn),60),Z:sp.Float(str(Zn),60)}).evalf(15)
print("J-Jred max:",max(abs(x) for x in (Jn-Jr)))
