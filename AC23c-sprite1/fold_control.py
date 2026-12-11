"""Planted fold for the indicator sine(M) of tangent.py: at fixed D = 3, alpha(z) has a maximum alpha_max = 2.2097... (SC02 3.4); the
level alpha = alpha_max is a fold of z, where M = [dF/dA, dF/du] must be singular. Control: sine(M) at the maximum, and at u* +- 1, 2."""
import sys, math
sys.path.insert(0, '/home/sprite/wac23c/solver/harmony/brownian')
import flint
from flint import arb
import sp_bvp2 as B
prec = 150
flint.ctx.prec = prec
X = '14'
D = arb(3)
P = B.Prob('3', X, '2', 26)
tol = arb(2)**(-prec + 20)
# alpha(z) along u from the explicit profile (z = 6, alpha = 2, A about 4) upward
u = arb(6).log(); A = arb(4); al = arb(2)
best = None
for k in range(40):
    uu = u + arb(k)/8
    al_, A_ = B.alpha_of_z(P, uu.exp(), A, al, tol)
    A, al = A_, al_
    if k % 4 == 0:
        print('u %.3f z %.3f alpha %s' % (float(uu.mid().str(10, radius=False)), float(uu.exp().mid().str(10, radius=False)), al.str(12, radius=False)), flush=True)
    if best is None or al > best[1]:
        best = (uu, al, A)
print('max on the scan: u', best[0].str(8, radius=False), 'alpha', best[1].str(12, radius=False))
a_fin, zst, Ast, d2 = B.alpha_max(P, best[0].exp(), best[2], best[1], tol, verbose=False)
ust = zst.log()
print('alpha_max(3) = %s at z = %s  (SC02: 2.2097330355922...)' % (a_fin.str(18, radius=False), zst.str(12, radius=False)))
h = arb(2)**(-prec//2)
def sine(alpha, u, A):
    def F(A, u):
        return P.F(u.exp(), A, alpha)
    f0 = F(A, u)
    f1 = F(A + h, u); f2 = F(A, u + h)
    a = ((f1[0]-f0[0])/h, (f1[1]-f0[1])/h); b = ((f2[0]-f0[0])/h, (f2[1]-f0[1])/h)
    det = a[0]*b[1] - a[1]*b[0]
    return abs(det)/((a[0]**2 + a[1]**2).sqrt()*(b[0]**2 + b[1]**2).sqrt()), max(abs(f0[0]), abs(f0[1])), det
print('at the maximum (fold):  sine(M) = %s   |F| = %s   det M = %s' % tuple(v.str(4, radius=False) for v in sine(a_fin, ust, Ast)))
for du in (-2, -1, 1, 2):
    uu = ust + arb(du)
    # a point of the family with the same alpha level is not needed: M at fixed alpha away from the fold, with A, alpha solved at that z
    al_, A_ = B.alpha_of_z(P, uu.exp(), Ast, a_fin, tol)
    print('u* %+d: alpha(z) = %s  sine(M at alpha(z)) = %s   |F| = %s   det M = %s' % ((du, al_.str(10, radius=False)) + tuple(v.str(4, radius=False) for v in sine(al_, uu, A_))))
