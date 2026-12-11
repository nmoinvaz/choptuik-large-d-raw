import sys, math
sys.path.insert(0, '/home/sprite/wac22/solver/harmony/brownian')
import flint
from flint import arb
import sp_bvp2 as B
flint.ctx.prec = 130
D = 200; al = arb(2)
P = B.Prob('200', '40', '14.1421', 28)
S, dS = P.inn(arb('4.4'), al)   # at xm
# integrate from 40 to a list of points and record, to see how a perturbation at 25.5 evolves
X0 = arb(40)
c1 = al*(P.D - al)/2; A = arb('4.4'); d1 = A*(al - P.D)/al; xa = X0**(-al)
S0 = A*xa*(1 + c1/X0**2 + d1*xa); dS0 = A*xa*(-al/X0 + c1*(-al-2)/X0**3 + d1*(-2*al)*xa/X0)
S2, dS2, n = B.integrate(X0, S0.mid(), dS0.mid(), arb('25.5'), al, P.D, 28, P.tol)
print('at 25.5: S', S2.str(12, radius=False), 'dS', dS2.str(12, radius=False))
for rel in ('0', '1e-6', '1e-3'):
    Sa, dSa, n = B.integrate(arb('25.5'), S2, (dS2*(1 + arb(rel))).mid(), arb('14.1421'), al, P.D, 28, P.tol)
    print('pert', rel, 'S(xm)', Sa.str(15, radius=False), 'dS(xm)', dSa.str(12, radius=False))
print('transverse perturbation (dS, dS\') = eps (1, p), p = x - (D+1)/x')
for xs in ('25.5', '20', '16'):
    # propagate base to xs first
    Sx, dSx, n = B.integrate(arb('25.5'), S2, dS2, arb(xs), al, P.D, 28, P.tol)
    x = arb(xs); p = x - (P.D + 1)/x
    eps = arb('1e-3')*Sx
    for e in (0, 1):
        Sa, dSa, n = B.integrate(x, Sx + e*eps, (dSx + e*eps*p).mid(), arb('14.1421'), al, P.D, 28, P.tol)
        print(' start x =', xs, 'pert', e, 'S(xm)', Sa.str(15, radius=False), 'dS(xm)', dSa.str(12, radius=False))
