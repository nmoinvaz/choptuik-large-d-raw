import sympy as sp
z, y, eps = sp.symbols('z y epsilon', positive=True)
s = z - 1
K = 3
sg = [sp.Function('s%d' % k)(y) for k in range(K + 1)]
al = [sp.Integer(2)] + [sp.Symbol('a%d' % k) for k in range(1, K + 1)]
Dw = lambda f: s*(1 - y)**2*sp.diff(f, y)
w = y/(s*(1 - y))
sig0 = 2*z*(1 - y)
sigma = sum(eps**k*(sig0 if k == 0 else sg[k]) for k in range(K + 1))
alpha = sum(eps**k*al[k] for k in range(K + 1))
sw = Dw(sigma); sww = Dw(sw)
E = eps*(4*w*sww + 2*sw) - (alpha*sigma - sigma**2 + 2*(w - 1 - eps - eps*w*sigma)*sw)
E = sp.expand(sp.simplify(E))
Ek = [sp.simplify(E.coeff(eps, k)) for k in range(K + 1)]
print('order 0 residual:', sp.simplify(Ek[0].subs(sg[1], 0)))
# the hierarchy as coded (R_k, P, Q)
sig = [sig0] + sg[1:]
P = 2*(1 - y)*(z*y - s); Q = 2*(1 - 2*z*(1 - y))
def R(k):
    sk1 = sig[k - 1]
    r = 4*s*(1 - y)**2*(y*(1 - y)*sp.diff(sk1, y, 2) - 2*y*sp.diff(sk1, y) + sp.diff(sk1, y))
    r += sum(2*y*(1 - y)*sig[i]*sp.diff(sig[k - 1 - i], y) for i in range(0, k))
    r += -al[k]*sig[0] - sum(al[j]*sig[k - j] for j in range(1, k))
    r += sum(sig[i]*sig[k - i] for i in range(1, k))
    return r
for k in range(1, K + 1):
    lhs = P*sp.diff(sig[k], y) + Q*sig[k]
    # E_k = R_k - lhs_k
    d = sp.simplify(sp.expand(Ek[k] - (R(k) - lhs)))
    print('order', k, 'E_k - (R_k - lhs_k) =', d)
