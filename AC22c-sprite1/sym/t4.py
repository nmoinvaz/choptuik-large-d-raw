import sympy as sp, pickle
z, y = sp.symbols('z y', positive=True)
s = z - 1; y1 = s/z
a1, sig1 = pickle.load(open('sig1.pkl', 'rb'))
Lg = sp.log(1 - y)
sig1 = sp.simplify(sig1.subs(sp.log(y - 1), Lg + sp.I*sp.pi))
print('sigma_1 =', sp.factor(sig1))
sig0 = 2*z*(1 - y)
P = 2*(1 - y)*(z*y - s); Q = 2*(1 - 2*z*(1 - y))
R1 = sp.simplify(8*z*(y - 1)**2*(y*z - 2*y - z + 1) - a1*sig0)
print('ODE residual sigma_1 (log(1-y) form):', sp.simplify(P*sp.diff(sig1, y) + Q*sig1 - R1))
sig = [sig0, sig1]; al = [2, a1]
k = 2
def R0_of(k, sig, al):
    sk1 = sig[k - 1]
    r = 4*s*(1 - y)**2*(y*(1 - y)*sp.diff(sk1, y, 2) - 2*y*sp.diff(sk1, y) + sp.diff(sk1, y))
    r += sum(2*y*(1 - y)*sig[i]*sp.diff(sig[k - 1 - i], y) for i in range(0, k))
    r += -sum(al[j]*sig[k - j] for j in range(1, k))
    r += sum(sig[i]*sig[k - i] for i in range(1, k))
    return r
R20 = sp.simplify(R0_of(2, sig, al))
rho0 = sp.simplify(R20.subs(y, y1))
rho1 = sp.simplify(sp.diff(R20, y).subs(y, y1))
a2 = sp.simplify((rho1 + 2*z*rho0)/(2*z))
print('alpha_2(z) =', a2)
print('alpha_2(4) =', sp.nsimplify(sp.simplify(a2.subs(z, 4))), sp.N(a2.subs(z, 4), 30))
a2p = sp.simplify(sp.diff(a2, z).subs(z, 4))
print("alpha_2'(4) =", a2p, sp.N(a2p, 30))
print('check vs (41/2 - 6 ln 2)/16:', sp.simplify(a2p - (sp.Rational(41, 2) - 6*sp.log(2))/16))
pickle.dump((a2, R20), open('a2.pkl', 'wb'))
