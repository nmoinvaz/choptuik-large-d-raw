import sympy as sp
J = sp.symbols('J')
w = sp.symbols('w', real=True)
I = sp.I
N = (-8*(w**2 + 2*I*w - 7)*J**3 - 4*I*(w**3 + 6*I*w**2 - 21*w - 15*I)*J**2
     + 2*I*(6*w**3 + 19*I*w**2 - 28*w - 2*I)*J - w*(w + I)*(w + 2*I)*(2*w + 3*I))
D = 2*(-2*I*J + w)*(-2*I*J + w - 2*I)*(-2*I*J + w - I)*(-2*I*J + w + I)*(-2*I*J + w + 2*I)
F = N/D
res = {}
for c in [-2, -1, 0, 1, 2]:
    p = sp.Rational(c, 2) - I*w/2
    r = sp.simplify(sp.limit((J - p)*F, J, p)) if False else sp.simplify((N/sp.diff(D, J)).subs(J, p))
    res[c] = sp.factor(sp.simplify(r))
    print(c, res[c])
print('sum all', sp.simplify(sum(res.values())))
print('even', sp.simplify(res[-2] + res[0] + res[2]))
print('odd', sp.simplify(res[-1] + res[1]))
