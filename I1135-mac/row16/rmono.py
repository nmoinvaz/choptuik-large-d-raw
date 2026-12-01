"""r_m^2 = ((m+1/2)^2+u)((m+1)^2+u)/(m+1)^2, u = w^2/4: the cross-multiplied monotonicity polynomial, and its
decomposition into terms that are >= 0 for k = m - 1 >= 0, 0 <= u <= 5 (DarbouxSigma.r_mono)."""
import sympy as sp
m, u, k = sp.symbols('m u k')
P = lambda m: ((m + sp.Rational(1, 2))**2 + u)*((m + 1)**2 + u)
D = sp.expand(P(m + 1)*(m + 1)**2 - P(m)*(m + 2)**2)
Dk = sp.expand(D.subs(m, 1 + k))
print('D(1+k,u) =', sp.collect(Dk, k))
rest = sp.expand(Dk - (2*k**5 + 24*k**4 + 114*k**3 + k**2*u + 268*k**2 + sp.Rational(569, 2)*k + sp.Rational(171, 4)
                       + (5 - u)*(2*u + sp.Rational(11, 2))*k + (5 - u)*(5*u + sp.Rational(81, 4))))
print('decomposition remainder:', rest)
assert rest == 0, 'the decomposition in r_mono must be exact'
print('m=1 root in u:', [sp.N(r) for r in sp.solve(Dk.subs(k, 0), u)])
w = sp.symbols('w')
r2 = lambda mm, ww: P(mm).subs(u, ww**2/4)/(mm + 1)**2
print('w=4: r0^2, r1^2 =', r2(0, 4), r2(1, 4), ' w=6: r1^2, r2^2 =', sp.N(r2(1, 6)), sp.N(r2(2, 6)))
