import sys; sys.path.insert(0,'/home/sprite/wac75/solver/harmony/implosion')
import euler_radial_checks as C, euler_radial_E as E
from flint import arb, acb
class A: K=60; prec=240; xi_m='0.5'; xi_c='0.2'; delta='0.04'; frac=0.2; S0_guess='3.5'
M,S,R = C.make(A,'')
for lam in ('0.7271690447665714680216716','1','2.5','0.3'):
    L = acb(arb(lam)); Pt,Qt = R.center_linear(L)
    ut1 = (Pt[1]+Qt[1])/2                       # Ut'(0): Ut = (Pt+Qt)/2, Pt0=1, Qt0=-1, St0 = 1
    pred = -L/(3*M.al*S.S0)
    print('lam',lam[:8],' Ut\'(0) from series', ut1.real.str(25,radius=False), ' predicted -lam/(3 al S0)', pred.real.str(25,radius=False), ' diff', abs(ut1-pred).mid().str(3,radius=False))
# v0 = (q-1)/(3 al): Ut'(0) of the profile = (P1+Q1)/2
P,Q = M.center_profile(S.S0)
print('profile U\'(0) =', ((P[1]+Q[1])/2).mid().str(25,radius=False), ' (q-1)/(3 al) =', ((M.q-1)/(3*M.al)).mid().str(25,radius=False))
