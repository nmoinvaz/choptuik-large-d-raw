import sys, time
sys.path.insert(0,'/home/sprite/wac75b/solver/harmony/implosion')
import euler_nonradial_checks as C
from flint import arb, acb
import argparse
a = argparse.Namespace(K=60, prec=240, xi_m='0.5', xi_c='0.2', delta='0.04', frac=0.2, S0_guess='auto')
M,S,P = C.polars(a,'',[1])
q=M.q; R=P[1]
for lam,w in ((q,'translation'),(q-1,'boost')):
    e,(Vc,V1,V2)=R.E(acb(lam), detail=True)
    mv=C.mode_vec(S,w)
    print(w,'Vc',[x.real.str(10,radius=False) for x in Vc])
    print('  mode',[x.str(10,radius=False) for x in mv])
    print('  ratio Vc/mode',[ (Vc[i]/mv[i]).real.str(10,radius=False) for i in range(3)])
    print('  cross_rel', C.cross_rel(Vc,mv).str(3,radius=False))
    ms=(abs(C.det3(V1,V2,mv))/(C.vnorm(V1)*C.vnorm(V2)*C.vnorm(mv))).mid()
    print('  mode in span(V1,V2):', ms.str(3,radius=False))
    print('  V1',[x.real.str(6,radius=False) for x in V1],'V2',[x.real.str(6,radius=False) for x in V2])
print('----')
lam=q
e,(Vc,V1,V2)=R.E(acb(lam), detail=True)
print('E', e.str(10,radius=False))
d=C.det3(Vc,V1,V2); print('det3', d.str(10,radius=False))
kap=R.rad.kappa(acb(lam))[0]; print('kappa', kap.str(10,radius=False), (-kap).rgamma().str(10,radius=False))
print('Vc type', type(Vc[0]), Vc[0].str(5))
