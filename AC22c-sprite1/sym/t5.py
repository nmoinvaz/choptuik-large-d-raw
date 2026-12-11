import sympy as sp, pickle
z, y = sp.symbols('z y', positive=True)
Lg = sp.Symbol('L')       # L = log(1 - y); dL/dy = -1/(1-y)
a2, R20 = pickle.load(open('a2.pkl', 'rb'))
a1 = 4*(z - 2)/z**2
s = z - 1; y1 = s/z
sig0 = 2*z*(1 - y)
# R2 = R2^(0) - a2 sigma_0 ; R20 contains log(1 - y) and log(z); replace by symbols
R20 = R20.subs(sp.log(1 - y), Lg)
lz = sp.Symbol('lz')    # log z
a2s = a2.subs(sp.log(z**(-z**3 + 7*z**2 - 14*z + 8)), (-z**3 + 7*z**2 - 14*z + 8)*lz)
a2s = sp.simplify(a2s)
print('alpha_2 =', a2s)
R2 = sp.expand(R20 - a2s*sig0)
G = sp.together(R2/((1 - y)**2*(z*y - s)**2))
# coefficients of L^j
Gp = sp.Poly(sp.expand(sp.numer(G)), Lg)
den = sp.denom(G)
print('denominator', sp.factor(den), ' degree in L', Gp.degree())
zz = sp.Integer(4)
tot = 0
for (j,), cj in Gp.terms():
    gj = sp.apart(sp.simplify(cj.subs(z, zz)/den.subs(z, zz)), y)
    print('j =', j, ': coefficient (z = 4) =', gj)
