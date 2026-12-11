"""Find the explicit alpha = 2 profile of (97) in closed form: ansatz S = a (1 + e x^2)/(1 + b x^2)^2, a = 4/(D-2) (planted).
Prints the solution of the residual's polynomial coefficients; exit 0 if some (e, b) makes the residual vanish identically."""
import sympy as sp
x, D, e, b = sp.symbols('x D e b', positive=True)
a = 4/(D - 2)
S = a*(1 + e*x**2)/(1 + b*x**2)**2
res = sp.diff(S, x, 2) + (D + 1)*sp.diff(S, x)/x + S*(x*sp.diff(S, x) + D*S) - x*sp.diff(S, x) - 2*S
num = sp.numer(sp.together(res))
coeffs = sp.Poly(sp.expand(num), x).coeffs()
sol = sp.solve(coeffs, [e, b], dict=True)
print('solutions (e, b):', sol)
print('S0 =', [sp.simplify(S.subs(s)) for s in sol])
raise SystemExit(0 if sol else 1)
