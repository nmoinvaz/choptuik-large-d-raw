import sys, math
sys.path.insert(0, '/home/sprite/wac22/solver/harmony/brownian')
import flint
from flint import arb
import sp_bvp2 as B
flint.ctx.prec = 130
D = 200; al = arb(2)
P = B.Prob('200', '40', '14.1421', 28)
X0 = arb(40); A = arb('4.4'); c1 = al*(P.D - al)/2; d1 = A*(al - P.D)/al; xa = X0**(-al)
S0 = A*xa*(1 + c1/X0**2 + d1*xa); dS0 = A*xa*(-al/X0 + c1*(-al-2)/X0**3 + d1*(-2*al)*xa/X0)
x = X0; Sb, dSb = S0.mid(), dS0.mid()
x2 = arb('30'); Sb, dSb, n = B.integrate(x, Sb, dSb, x2, al, P.D, 28, P.tol); x = x2
p = x - (P.D + 1)/x
Sp, dSp = (Sb*(1 + arb('1e-3'))).mid(), (dSb + arb('1e-3')*Sb*p).mid()
Sa, dSa = Sb, dSb
for xe in ('28', '26', '24', '22', '20', '18', '16', '14.5'):
    xe = arb(xe)
    Sa, dSa, n = B.integrate(x, Sa, dSa, xe, al, P.D, 28, P.tol)
    Sp, dSp, n = B.integrate(x, Sp, dSp, xe, al, P.D, 28, P.tol)
    x = xe
    print('x', x.str(4, radius=False), 'S', Sa.str(6, radius=False), 'dS=', (Sp-Sa).str(5, radius=False), ' ddS=', (dSp-dSa).str(5, radius=False), ' ratio dS/S', ((Sp-Sa)/Sa).str(4, radius=False), 'p_meas', ((dSp-dSa)/(Sp-Sa)).str(5, radius=False), 'p_pred', (x-(P.D+1)/x).str(5, radius=False))
