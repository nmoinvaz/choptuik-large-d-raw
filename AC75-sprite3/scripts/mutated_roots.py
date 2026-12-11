import sys; sys.path.insert(0,'/home/sprite/wac75/solver/harmony/implosion')
import euler_radial_E as E
import euler_radial_checks as C
from flint import arb, acb
class A: n=3; K=60; prec=240; xi_m='0.5'; xi_c='0.2'; delta='0.04'; frac=0.2; S0_guess='auto'
for mut in ('', 'coupling', 'lamshift', 'sign'):
    M,S,R = C.make(A, mut)
    for guess in (1.0, 0.0):
        f = lambda x: (R.E(acb(arb(x))).real / R.E(acb(arb(guess+0.3)),detail=True)[1]).mid()
        x0, x1 = guess, guess+0.01
        f0, f1 = f(x0), f(x1)
        for it in range(60):
            if f1 == f0: break
            x2 = x1 - f1*(x1-x0)/(f1-f0)
            x0,f0,x1 = x1,f1,x2; f1 = f(x1)
            if abs(float(f1.mid()))<1e-30: break
        print('mutate', repr(mut), 'root of E reached from', guess, '=', float(x1.mid()) if hasattr(x1,'mid') else x1)
