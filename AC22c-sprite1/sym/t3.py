import sympy as sp
z, y, t = sp.symbols('z y t', positive=True)
s = z - 1
y1 = s/z
sig0 = 2*z*(1 - y)
P = 2*(1 - y)*(z*y - s); Q = 2*(1 - 2*z*(1 - y))
h = (s - z*y)*(1 - y)
print('homogeneous solution residual:', sp.simplify(P*sp.diff(h, y) + Q*h))
def R0_of(k, sig, al):
    sk1 = sig[k - 1]
    r = 4*s*(1 - y)**2*(y*(1 - y)*sp.diff(sk1, y, 2) - 2*y*sp.diff(sk1, y) + sp.diff(sk1, y))
    r += sum(2*y*(1 - y)*sig[i]*sp.diff(sig[k - 1 - i], y) for i in range(0, k))
    r += -sum(al[j]*sig[k - j] for j in range(1, k))
    r += sum(sig[i]*sig[k - i] for i in range(1, k))
    return r
# k = 1
R10 = sp.factor(R0_of(1, [sig0], [None]))
print('R1^(0) =', R10)
a1 = sp.simplify((sp.diff(R10, y).subs(y, y1) + 2*z*R10.subs(y, y1))/(2*z))
print('alpha_1 =', sp.factor(a1))
print('alpha_1 max: z* =', sp.solve(sp.diff(a1, z), z), ' value', [sp.simplify(a1.subs(z, v)) for v in sp.solve(sp.diff(a1, z), z)])
R1 = sp.simplify(R10 - a1*sig0)
# sigma_1 = -(h/2) int_0^y R1 / ((1-y)^2 (zy - s)^2) dy
integrand = sp.apart(sp.simplify(R1/((1 - y)**2*(z*y - s)**2)), y)
print('integrand =', integrand)
I = sp.integrate(integrand, y)
I = I - I.subs(y, 0)
sig1 = sp.simplify(-h/2*I)
print('sigma_1 =', sig1)
chk = sp.simplify(P*sp.diff(sig1, y) + Q*sig1 - R1)
print('ODE residual of sigma_1:', chk, '; sigma_1(0) =', sp.simplify(sig1.subs(y, 0)))
import pickle
pickle.dump((a1, sig1), open('sig1.pkl', 'wb'))
