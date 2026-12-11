"""Sympy check (symbolic, not certified) of the linearization derived for the mode count.
Time-dependent equation for u = s/r^D in the scaling of SC02 (97), alpha = 2, tau = -ln(T - t), x = r/sqrt(2(T-t)):
   2 S_tau = S'' + (D+1) S'/x + S (x S' + D S) - x S' - 2 S
Steady: SC02 (97) at alpha = 2.  Linearization S = S0 + eps e^{lam tau} psi:
   psi'' + (D+1) psi'/x + (S0 - 1) x psi' + (2 D S0 + x S0' - 2 - 2 lam) psi = 0
Checks: (1) the explicit profile S0 = 4/(D - 2 + x^2) (found by explicit_profile.py) solves (97) at alpha = 2;
(2) the gauge mode psi = 2 S0 + x S0' (time shift T -> T + delta) solves the linearized equation at lam = 1;
(3) mutation: lam = 1.3 with the same psi must NOT solve it.  Exit 0 only if (1), (2) hold and (3) fails to solve."""
import sympy as sp
x, D, lam = sp.symbols('x D lam', positive=True)
S0 = 4/(D - 2 + x**2)
steady = sp.diff(S0, x, 2) + (D + 1)*sp.diff(S0, x)/x + S0*(x*sp.diff(S0, x) + D*S0) - x*sp.diff(S0, x) - 2*S0
r1 = sp.simplify(steady)
psi = 2*S0 + x*sp.diff(S0, x)
def lin(l):
    return sp.simplify(sp.diff(psi, x, 2) + (D + 1)*sp.diff(psi, x)/x + (S0 - 1)*x*sp.diff(psi, x)
                       + (2*D*S0 + x*sp.diff(S0, x) - 2 - 2*l)*psi)
r2 = lin(1)
r3 = lin(sp.Rational(13, 10))
print('(1) steady residual of explicit profile:', r1)
print('(2) linearized residual of gauge mode at lam = 1:', r2)
print('(3) linearized residual at lam = 1.3 (must be nonzero):', sp.factor(r3))
ok = (r1 == 0) and (r2 == 0) and (r3 != 0)
print('PASS' if ok else 'FAIL')
raise SystemExit(0 if ok else 1)
