import sympy as sp, pickle, time
t0 = time.time()
y = sp.symbols('y', positive=True)
tau = sp.symbols('tau')
z = sp.Integer(4); s = z - 1; y1 = sp.Rational(3, 4)
L = sp.log(1 - y)
a1 = sp.Rational(1, 2); a2 = sp.Rational(11, 16)
sig0 = 2*z*(1 - y)
F = pickle.load(open('F2.pkl', 'rb'))
F = F.subs(sp.log(y - 1), L)           # iπ cancels in F(y) - F(0)
F0 = sp.limit(F, y, 0)
print('F(0) =', F0)
h = (s - z*y)*(1 - y)
sig2 = -(h/2)*(F - F0)
sig2 = sp.simplify(sig2)
print('sigma_2 =', sig2, ' [%.0fs]' % (time.time() - t0))
zs = sp.Symbol('zs', positive=True)
sig1 = -2*(y - 1)*(12*y*L + 16*y - 9*L)/3
P = 2*(1 - y)*(z*y - s); Q = 2*(1 - 2*z*(1 - y))
# ODE residual of sigma_2 and sigma_2(0)
def R0_of(k, sig, al):
    sk1 = sig[k - 1]
    r = 4*s*(1 - y)**2*(y*(1 - y)*sp.diff(sk1, y, 2) - 2*y*sp.diff(sk1, y) + sp.diff(sk1, y))
    r += sum(2*y*(1 - y)*sig[i]*sp.diff(sig[k - 1 - i], y) for i in range(0, k))
    r += -sum(al[j]*sig[k - j] for j in range(1, k))
    r += sum(sig[i]*sig[k - i] for i in range(1, k))
    return r
R2 = R0_of(2, [sig0, sig1], [2, a1]) - a2*sig0
print('ODE residual of sigma_2:', sp.simplify(P*sp.diff(sig2, y) + Q*sig2 - R2), '; sigma_2(0) =', sp.simplify(sig2.subs(y, 0)))
# local data of sigma_2 at y1 by series in tau
ser = sp.series(sig2.subs(y, y1 + tau), tau, 0, 5).removeO()
ser = sp.expand(ser)
print('sigma_2 at y1: series', sp.simplify(ser), '  [%.0fs]' % (time.time() - t0))
sig2_loc = ser.subs(tau, y - y1)
pickle.dump((sig2, ser), open('sig2.pkl', 'wb'))
# alpha_3 from R_3^(0) at y1: use the series of sigma_2 (exact to tau^4) and the closed form of sigma_1
R30 = R0_of(3, [sig0, sig1, sig2_loc], [2, a1, a2])
rho0 = sp.simplify(sp.expand(R30).subs(y, y1)); rho1 = sp.simplify(sp.diff(sp.expand(R30), y).subs(y, y1))
a3 = sp.simplify((rho1 + 2*z*rho0)/(2*z))
print('alpha_3(4) =', a3, '=', sp.N(a3, 30))
target = -sp.Rational(1, 4) - (41 - 12*sp.log(2))**2/128
print('target -1/4 - (41 - 12 ln 2)^2/128 =', sp.N(target, 30), ' difference:', sp.simplify(sp.expand(a3 - target)))
pickle.dump(a3, open('a3.pkl', 'wb'))
