"""#1130: the hand derivatives of the Lean files against sympy's diff (independent of Lean).
Usage: python derivs.py [--mutate=NAME]; exit 1 if a check fails. A mutation must make its check fail."""
import sys, sympy as sp
mut = next((a.split('=')[1] for a in sys.argv[1:] if a.startswith('--mutate=')), None)
y, n, w, eps, E, Ex = sp.symbols('y n omega epsilon E Ex')
P, M, A, C, At, Ax = (sp.Function(s)(y) for s in ('P', 'M', 'A', 'C', 'At', 'Ax'))
d = lambda f: sp.diff(f, y)
hrhs = lambda p, m, a: (p**2 + m**2 + (n - 1)*(1 - a**2))/2
hrhsx = lambda p, m, a, px, mx, ax: p*px + m*mx - (n - 1)*a*ax
flux = lambda x, p, m, c: c*(p**2 - m**2)/(2*x)
fluxx = lambda x, p, m, c, px, mx, cx: (cx*(p**2 - m**2)/(2*x) + c*(p*px - m*mx)/x
                                       - (0 if mut == 'fluxx' else 1)*c*(p**2 - m**2)/(2*x**2))
resA = lambda x, p, m, a, c, at, ax: (at + x*ax)/a - flux(x, p, m, c)
resAx = lambda x, p, m, a, c, at, ax, px, mx, cx, atx, axx: ((atx + (0 if mut == 'resAx' else 1)*ax + x*axx)/a
                                                           - (at + x*ax)*ax/a**2 - fluxx(x, p, m, c, px, mx, cx))
resS = lambda x, p, m, a, ax: x*ax/a - hrhs(p, m, a)
resSt = lambda x, p, m, a, pt, mt, at, ax, atx: x*atx/a - x*ax*at/a**2 - hrhsx(p, m, a, pt, mt, at)
x = sp.Symbol('x')
checks = {
  'hrhsx': (d(hrhs(P, M, A)), hrhsx(P, M, A, d(P), d(M), d(A)) * (2 if mut == 'hrhsx' else 1)),
  'fluxx': (d(flux(y, P, M, C)), fluxx(y, P, M, C, d(P), d(M), d(C))),
  # A' = a_x, as hasDerivAt_resA assumes (hA : HasDerivAt A (Ax x) x)
  'resAx': (d(resA(y, P, M, A, C, At, Ax)).subs(sp.Derivative(A, y), Ax), resAx(y, P, M, A, C, At, Ax, d(P), d(M), d(C), d(At), d(Ax))),
  # resS in tau: y plays tau, x fixed
  'resSt': (d(resS(x, P, M, A, Ax)), resSt(x, P, M, A, d(P), d(M), d(A), Ax, d(Ax))),
  'B':     (d(1/A**2), -2*d(A)/A**3 * (sp.Rational(1, 2) if mut == 'B' else 1)),
}
# G-frame p and m rows: d/d eps at 0 of form S's rows along F0 + eps E F1 equals E * rowG
c0, B0, p0, m0, p0x, p0t, m0x, m0t, c1, B1, p1, m1, p1x, p1t, m1x, m1t = sp.symbols(
    'c0 B0 p0 m0 p0x p0t m0x m0t c1 B1 p1 m1 p1x p1t m1x m1t')
lam = n/(x*(x**2 - 1)) * (-1 if mut == 'rowG' else 1)
g0 = lambda c, B: (n - 1)*c*(1/B - 1)
dg = (n - 1)*(c1*(1/B0 - 1) - c0*B1/B0**2)
rowP = lambda c, G, p, m, px, pt: x*(x - c)*px + w*x*pt - G*p + c*p - n/2*c*(p + m)
rowM = lambda c, G, p, m, mx, mt: x*(x + c)*mx + w*x*mt + G*m - c*m + n/2*c*(p + m)
cc, BB = c0 + eps*E*c1, B0 + eps*E*B1
Exv = E*n/(x*(x**2 - 1))
rowGp = x*(x - c0)*(p1x + lam*p1) - x*c1*p0x + w*x*p1t - dg*p0 - g0(c0, B0)*p1 + c1*p0 + c0*p1 \
    - n/2*(c1*(p0 + m0) + c0*(p1 + m1))
rowGm = x*(x + c0)*(m1x + lam*m1) + x*c1*m0x + w*x*m1t + dg*m0 + g0(c0, B0)*m1 - c1*m0 - c0*m1 \
    + n/2*(c1*(p0 + m0) + c0*(p1 + m1))
checks['rowGp'] = (sp.diff(rowP(cc, g0(cc, BB), p0 + eps*E*p1, m0 + eps*E*m1, p0x + eps*(Exv*p1 + E*p1x),
                                p0t + eps*E*p1t), eps).subs(eps, 0), E*rowGp)
checks['rowGm'] = (sp.diff(rowM(cc, g0(cc, BB), p0 + eps*E*p1, m0 + eps*E*m1, m0x + eps*(Exv*m1 + E*m1x),
                                m0t + eps*E*m1t), eps).subs(eps, 0), E*rowGm)
# E = exp(n S0), S0 = -ln y + ln(1 - y^2)/2: E' = E n S0'
S0 = -sp.log(y) + sp.log(1 - y**2)/2
checks['E'] = (d(sp.exp(n*S0)), sp.exp(n*S0)*n/(y*(y**2 - 1)) * (1 if mut != 'E' else 2))
# centre jet: d/dy (y^s P) = s y^s P / y
s_, P_ = sp.symbols('s P')
checks['jet'] = (d(y**s_*P_), (s_ + (1 if mut == 'jet' else 0))*y**s_*P_/y)
bad = 0
for k, (lhs, rhs) in checks.items():
    ok = sp.simplify(lhs - rhs) == 0
    bad += not ok
    print(f"{k:6s} {'PASS' if ok else 'FAIL'}")
print(f"mutate={mut} failures={bad}")
sys.exit(1 if bad else 0)
