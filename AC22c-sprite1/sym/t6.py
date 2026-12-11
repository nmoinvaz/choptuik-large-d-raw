import sympy as sp, pickle, time
t0 = time.time()
y = sp.symbols('y', positive=True)
tau = sp.symbols('tau')
z = sp.Integer(4); s = z - 1; y1 = sp.Rational(3, 4)
L = sp.log(1 - y)
a1 = sp.Rational(1, 2); a2 = sp.Rational(11, 16)
sig0 = 2*z*(1 - y)
# sigma_1 at z = 4 (closed form from t3/t4, log(1-y) form)
zs = sp.Symbol('zs', positive=True)
sig1_z = -4*(y - 1)*(y*zs**3*L - 3*y*zs**2*L + 3*y*zs**2 + 2*y*zs*L - 4*y*zs - zs**3*L + 4*zs**2*L - 5*zs*L + 2*L)/(zs*(zs - 1))
sig1 = sp.simplify(sig1_z.subs(zs, 4))
print('sigma_1(z=4) =', sig1)
P = 2*(1 - y)*(z*y - s); Q = 2*(1 - 2*z*(1 - y))
def R0_of(k, sig, al):
    sk1 = sig[k - 1]
    r = 4*s*(1 - y)**2*(y*(1 - y)*sp.diff(sk1, y, 2) - 2*y*sp.diff(sk1, y) + sp.diff(sk1, y))
    r += sum(2*y*(1 - y)*sig[i]*sp.diff(sig[k - 1 - i], y) for i in range(0, k))
    r += -sum(al[j]*sig[k - j] for j in range(1, k))
    r += sum(sig[i]*sig[k - i] for i in range(1, k))
    return r
R20 = R0_of(2, [sig0, sig1], [2, a1])
R2 = sp.simplify(R20 - a2*sig0)
# alpha_2 solvability check at z = 4
rho0 = sp.simplify(R20.subs(y, y1)); rho1 = sp.simplify(sp.diff(R20, y).subs(y, y1))
print('alpha_2(4) from the solvability condition:', sp.simplify((rho1 + 2*z*rho0)/(2*z)))
G = R2/((1 - y)**2*(z*y - s)**2)
# integrate: G = sum_j g_j(y) L^j
Ls = sp.Symbol('Ls')
Gs = sp.expand(sp.simplify(G).subs(L, Ls))
Gs = sp.together(sp.simplify(sp.simplify(G).subs(L, Ls)))
num = sp.Poly(sp.expand(sp.numer(Gs)), Ls); den = sp.denom(Gs)
F = 0
for (j,), cj in num.terms():
    gj = sp.apart(sp.simplify(cj/den), y)
    F += sp.integrate(gj*L**j, y)
F = sp.simplify(F)
print('F =', F, '  [%.0fs]' % (time.time() - t0))
pickle.dump(F, open('F2.pkl', 'wb'))
# check derivative
print('dF/dy - G =', sp.simplify(sp.diff(F, y) - G))
