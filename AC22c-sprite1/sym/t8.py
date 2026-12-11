# alpha_3(z) in closed form: sigma_2 with z symbolic
import sympy as sp, pickle, time
t0 = time.time()
z, y, tau = sp.symbols('z y tau', positive=True)
lz = sp.Symbol('lz')          # log z
L = sp.log(1 - y)
s = z - 1; y1 = s/z
a1 = 4*(z - 2)/z**2
a2 = 8*(5*z**3 - 26*z**2 + 31*z - 6 - lz*(z**3 - 7*z**2 + 14*z - 8))/z**4
sig0 = 2*z*(1 - y)
sig1 = -4*(y - 1)*(y*z**3*L - 3*y*z**2*L + 3*y*z**2 + 2*y*z*L - 4*y*z - z**3*L + 4*z**2*L - 5*z*L + 2*L)/(z*(z - 1))
P = 2*(1 - y)*(z*y - s); Q = 2*(1 - 2*z*(1 - y))
def R0_of(k, sig, al):
    sk1 = sig[k - 1]
    r = 4*s*(1 - y)**2*(y*(1 - y)*sp.diff(sk1, y, 2) - 2*y*sp.diff(sk1, y) + sp.diff(sk1, y))
    r += sum(2*y*(1 - y)*sig[i]*sp.diff(sig[k - 1 - i], y) for i in range(0, k))
    r += -sum(al[j]*sig[k - j] for j in range(1, k))
    r += sum(sig[i]*sig[k - i] for i in range(1, k))
    return r
R2 = sp.expand(R0_of(2, [sig0, sig1], [2, a1]) - a2*sig0)
G = sp.together(R2/((1 - y)**2*(z*y - s)**2))
Ls = sp.Symbol('Ls')
Gs = sp.together(G.subs(L, Ls))
num = sp.Poly(sp.expand(sp.numer(Gs)), Ls); den = sp.denom(Gs)
print('denominator:', sp.factor(den), '[%.0fs]' % (time.time() - t0), flush=True)
gj = {}
for (j,), cj in num.terms():
    gj[j] = sp.apart(sp.factor(cj/den), y)
    print('j =', j, ':', gj[j], flush=True)
pickle.dump(gj, open('G2_z.pkl', 'wb'))
