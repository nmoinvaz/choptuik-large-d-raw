import sys, math, time; sys.path.insert(0,'/home/sprite/wac75/solver/harmony/implosion')
import euler_radial_checks as C, euler_radial_E as E
from flint import arb, acb
class A: n=3; K=60; prec=240; xi_m='0.5'; xi_c='0.2'; delta='0.04'; frac=0.2; S0_guess='auto'
class B(A): K=80; prec=300; delta='0.03'; xi_c='0.25'; frac=0.15
M,S,R = C.make(A,''); M2,S2,R2 = C.make(B,'')
for z in ('0.5+0.3j','6+6j','12+12j','20+20j','0.5+14j','0.02+14j','0.02+12j','1+20j','0.02+30j','30+0j'):
    zz=complex(z); lam=acb(arb(zz.real),arb(zz.imag))
    t0=time.time(); e1=R.E(lam); t1=time.time()-t0; e2=R2.E(lam)
    f=lambda e: not math.isnan(float(e.real.mid()))
    rel=(abs(e1-e2)/max(abs(e1),abs(e2))).mid() if f(e1) and f(e2) else None
    print(z.ljust(10), 'finite' if f(e1) else 'NaN', ' rel diff K60 vs K80 (same xi_m):', rel.str(3,radius=False) if rel is not None else 'n/a', ' t', round(t1,2))
print('zero tests', C.zero_test(R,1).str(3,radius=False), C.zero_test(R,0).str(3,radius=False))
