import sys; sys.path.insert(0,'/home/sprite/wac75/solver/harmony/implosion')
import mpmath as mp
import euler_radial_E as E
from flint import arb, acb
from fractions import Fraction
base = E.table_r('7/5', 3)
def root(R, guess, scale_at='0.3'):
    sc = R.E(acb(arb(scale_at)), detail=True)[1]
    f = lambda x: (R.E(acb(x)).real / sc).mid()
    x0, x1 = arb(guess), arb(guess) + arb('0.01'); f0, f1 = f(x0), f(x1)
    for _ in range(60):
        if f1 == f0: break
        x2 = (x1 - f1*(x1-x0)/(f1-f0)).mid(); x0,f0,x1 = x1,f1,x2; f1 = f(x1)
        if abs(f1) < arb('1e-40'): break
    return x1
out = {}
for d in ('0', '1e-12', '-1e-12', '1e-10', '-1e-10'):
    rs = str(Fraction(base) + Fraction(d))
    # rstr must be parseable by Fraction: use a decimal string
    from decimal import Decimal, getcontext
    getcontext().prec = 60
    rs = str(Decimal(base) + Decimal(d))
    M = E.Model(K=60, rstr=rs)
    S = E.Setup(M); S.tune(M.sP[0])
    R = E.Radial(S)
    r72 = root(R, 0.7); r1 = root(R, 0.95); r0 = root(R, 0.05)
    out[d] = (r72, r1, r0, S.mismatch[0])
    print('dr =', d.ljust(7), ' root~0.727:', r72.str(20,radius=False), ' root~1:', r1.str(20,radius=False), ' root~0:', r0.str(8,radius=False), ' P mismatch at xi_m', S.mismatch[0].str(3,radius=False))
b = out['0'][0]
for d in ('1e-12','-1e-12','1e-10'):
    print('d lam(0.727)/dr from', d, '=', ((out[d][0]-b)/arb(d)).str(8,radius=False), ' d lam(1)/dr =', ((out[d][1]-1)/arb(d)).str(8,radius=False))
