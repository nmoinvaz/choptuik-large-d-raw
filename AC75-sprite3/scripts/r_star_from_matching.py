import sys; sys.path.insert(0,'/home/sprite/wac75/solver/harmony/implosion')
import euler_radial_E as E
from decimal import Decimal, getcontext
getcontext().prec = 80
from flint import arb
base = Decimal(E.table_r('7/5', 3))
def mism(dr, **kw):
    M = E.Model(rstr=str(base + dr), **kw)
    S = E.Setup(M, **{k: v for k, v in kw.items() if False})
    S.tune(M.sP[0])
    return S.mismatch[0]
for label, kw in (('A K=60 xi_m=0.5', dict(K=60)), ('B K=80 xi_m=0.6', dict(K=80, prec=300))):
    def f(dr):
        M = E.Model(rstr=str(base + dr), **kw)
        if label[0] == 'A':
            S = E.Setup(M)
        else:
            S = E.Setup(M, xi_m='0.6', xi_c='0.25', delta='0.03', frac=0.15)
        S.tune(M.sP[0])
        return S.mismatch[0]
    x0, x1 = Decimal('0'), Decimal('1e-26')
    f0, f1 = f(x0), f(x1)
    for _ in range(8):
        # secant in Decimal using arb values converted
        a0 = Decimal(f0.mid().str(40, radius=False)); a1 = Decimal(f1.mid().str(40, radius=False))
        x2 = x1 - a1 * (x1 - x0) / (a1 - a0)
        x0, f0, x1 = x1, f1, x2
        f1 = f(x1)
        if abs(Decimal(f1.mid().str(40, radius=False))) < Decimal('1e-40'): break
    print(label, ' r* - r_table =', '%.4e' % x1, ' => r* =', str(base + x1)[:40], ' mismatch there', f1.str(3, radius=False))
