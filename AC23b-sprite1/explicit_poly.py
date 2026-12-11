"""Closed forms for the explicit profile S0 = 4/(a+x^2), a = D-2: eigenfunctions psi = P(x^2)/(a+x^2)^m, deg P = n,
solve L psi = 2 lam psi with psi ~ x^(2n-2m) = x^(-2-2lam), so lam = m-n-1.  Solve for P's coefficients (linear in P)."""
import sympy as sp, sys
x, lam = sp.symbols('x lam')
def test(D, m, n):
    a = D - 2
    S0 = 4/(a + x**2)
    cs = sp.symbols('c0:%d' % (n + 1))
    P = sum(c*x**(2*k) for k, c in enumerate(cs))
    psi = P/(a + x**2)**m
    lamv = m - n - 1
    R = sp.diff(psi, x, 2) + sp.Rational(D + 1)*sp.diff(psi, x)/x + (S0 - 1)*x*sp.diff(psi, x) + (2*D*S0 + x*sp.diff(S0, x) - 2 - 2*lamv)*psi
    num = sp.numer(sp.together(sp.simplify(R*(a + x**2)**(m + 2))))
    num = sp.expand(num)
    eqs = sp.Poly(num, x).coeffs()
    sol = sp.solve(eqs + [cs[0] - 1], cs, dict=True)
    return lamv, sol
for D in (3, 4, 6, 8):
    print('D =', D)
    for m in range(0, 7):
        for n in range(0, m + 1):
            lamv, sol = test(D, m, n)
            if sol and lamv > -3:
                print('  m=%d n=%d lam=%d' % (m, n, lamv), sol[0] if len(str(sol[0])) < 100 else 'ok')
