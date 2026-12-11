import sys; sys.path.insert(0,'/home/sprite/wac75/solver/harmony/implosion')
import euler_radial_checks as C, euler_radial_E as E
from flint import arb
class A: n=3; K=60; prec=240; xi_m='0.5'; xi_c='0.2'; delta='0.04'; frac=0.2; S0_guess='auto'
M,S,R = C.make(A,'')
al,q = M.al,M.q
d = S.delta; K=M.K
Pp = E.horner_at(M.sP[:K+1], d).mid(); Qp = E.horner_at(M.sQ[:K+1], d).mid()
outer = E.build_mesh(M, 1+d, Pp, Qp, arb(1000), 0.2)
def ab(P,Q,xi):
    return q*xi+((1+al)*P+(1-al)*Q)/2, q*xi+((1-al)*P+(1+al)*Q)/2
mina=None; sb_in=[]; sb_out=[]
for name,nodes in (('centre side',S.center),('sonic side (xi<1)',S.sonic_nodes),('outer (xi>1)',outer)):
    amin=None; bmin=None; bmax=None
    for nd in nodes:
        # sample inside each node interval too
        for f in (0, 0.5):
            t = nd.h*f
            P = E.horner_at(nd.P,t); Q = E.horner_at(nd.Q,t); xi = nd.xi + t
            a,b = ab(P,Q,xi); a=float(a.mid()); b=float(b.mid())
            amin = a if amin is None else min(amin,a); bmin = b if bmin is None else min(bmin,b); bmax = b if bmax is None else max(bmax,b)
    print(name, ' min a =', round(amin,4), ' b in [', round(bmin,4), ',', round(bmax,4), ']')
