import sys, time
sys.path.insert(0,'/home/sprite/wac75b/solver/harmony/implosion')
import euler_nonradial_checks as C
from flint import arb, acb
import argparse
a = argparse.Namespace(K=60, prec=240, xi_m='0.5', xi_c='0.2', delta='0.04', frac=0.2, S0_guess='auto')
t=time.time()
M,S,P = C.polars(a,'',[1,2,3])
print('setup', time.time()-t, 'mismatch', S.mismatch[0].str(3), S.mismatch[1].str(3))
q=M.q
print('q', q.str(25))
R=P[1]
for lam in (q, q-1, arb('2.5'), arb('0.3')):
    t=time.time(); e,(Vc,V1,V2)=R.E(acb(lam), detail=True); 
    print(lam.str(8), 'E', e.real.str(8,radius=False), 'time', round(time.time()-t,2), 'lead resid', R.centre_lead_resid.str(3,radius=False))
    print('  Vc', [x.real.str(6,radius=False) for x in Vc]); 
print('radius ratio', max(abs(float(nd.h.mid()))/P[l].pol_radius[id(nd)] for l in (1,2,3) for nd in S.center+S.sonic_nodes[:-1]), 0)
print('z test q', C.zero_test(R,q).str(3,radius=False), 'q-1', C.zero_test(R,q-1).str(3,radius=False))
