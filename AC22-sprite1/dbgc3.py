import sys
sys.path.insert(0, '/home/sprite/wac22/solver/harmony/brownian')
import flint
from flint import arb, acb
import sp_bvp2 as B
import sweep_circle as C
flint.ctx.prec = 130
for th, X, xm in ((0.0, '15.66', '3.1623'), (0.3, '15.7', '3.16'), (0.8, '15.7', '3.16'), (1.5707963, '15.7', '3.16')):
    D = acb(0, arb(th)).exp()*10
    P = C.ProbC(D, X, xm, 28); P.nl = 0
    zc = 2*D/(D-2)
    So, dSo = P.out(zc, acb(2))
    best = None
    for dA in (0, ):
        pass
    # solve 1-D for A at alpha = 2 by Newton on F1
    A = 4*D/(D+2)
    hh = arb(2)**(-65)
    for it in range(6):
        Si, dSi = P.inn(A, acb(2))
        Sj, dSj = P.inn(A + hh, acb(2))
        f = So - Si; J = -(Sj - Si)/hh
        A = (A - f/J).mid()
        print(th, it, 'F1', abs(f).str(3, radius=False), 'F2', abs(dSo - dSi).str(3, radius=False), 'A', A.real.str(6, radius=False), A.imag.str(6, radius=False), flush=True)
    print('   4D/(D+2) =', (4*D/(D+2)).real.str(6, radius=False), (4*D/(D+2)).imag.str(6, radius=False))
