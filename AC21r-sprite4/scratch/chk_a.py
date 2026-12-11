# (a) (W,Z) -> (q,T) -> (p,T), symbolic; independent of the enclosure code
import sympy as sp
r,al,S,T,q,p=sp.symbols('r alpha S T q p',positive=True)
W,Z=sp.symbols('W Z')
aW,bW=(1+2*al)/2,(1-al)/2; aZ,bZ=(1-al)/2,(1+2*al)/2
cWw,cWz=(1+al)/2,(1-al)/2; cZw,cZz=(1-al)/2,(1+al)/2
NW=-(r+aW*W+bW*Z)*W+al/2*Z**2; NZ=-(r+aZ*W+bZ*Z)*Z+al/2*W**2
DW=1+cWw*W+cWz*Z; DZ=1+cZw*W+cZz*Z
FW,FZ=NW*DZ,NZ*DW
sub={W:T+S,Z:T-S}
Sdot=sp.expand(((FW-FZ)/2).subs(sub)); Tdot=sp.expand(((FW+FZ)/2).subs(sub))
c=-(2*al+1)*T**2+((al-1)*r-3*al-1)*T-r
# q = S^2: qdot = 2 S Sdot
qdot=sp.expand(2*S*Sdot)
claim_q=2*S**2*(al**2*S**2+c)
claim_T=S**2*(3*al**2*T+al*(r-1))-T*(T+1)*(T+r)
print("qdot residual:",sp.simplify(qdot-sp.expand(claim_q)))
print("Tdot residual:",sp.simplify(Tdot-sp.expand(claim_T)))
# p = 1/q, dpsi = p dsigma: dp/dsigma = p * d(1/q)/dpsi = p*(-qdot/q^2)
q_=sp.Symbol('q_',positive=True)
qdq=2*q_*(al**2*q_+c); Tdq=q_*(3*al**2*T+al*(r-1))-T*(T+1)*(T+r)
dp=sp.simplify((1/q_**1)*(-qdq/q_**2)).subs(q_,1/p)   # p * (-qdot/q^2) with p=1/q
dp=sp.simplify(sp.Rational(1)*(-qdq/q_**2)/q_).subs(q_,1/p)
dT=sp.simplify((Tdq/q_)).subs(q_,1/p)
print("dp/dsigma =",sp.expand(dp)); print("dT/dsigma =",sp.expand(dT))
claim_dp=-2*al**2*p-2*c*p**2
claim_dT=3*al**2*T+al*(r-1)-p*T*(T+1)*(T+r)
print("p residual:",sp.simplify(dp-claim_dp)," T residual:",sp.simplify(dT-claim_dT))
# P0: p=0, dT=0 -> T*, eigenvalues
Tst=sp.solve(claim_dT.subs(p,0),T)[0]; print("T* =",Tst)
Jp=sp.Matrix([[sp.diff(claim_dp,p),sp.diff(claim_dp,T)],[sp.diff(claim_dT,p),sp.diff(claim_dT,T)]]).subs(p,0).subs(T,Tst)
print("J(P0) =",sp.simplify(Jp)); print("eigs:",Jp.eigenvals())
# jmu - J determinant at P0: no positive-integer resonance for j>=2
j=sp.Symbol('j'); mu=-2*al**2
print("det(j mu - J) =",sp.factor((j*mu*sp.eye(2)-Jp).det()))
