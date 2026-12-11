import sys, pickle
sys.path.insert(0, '/home/sprite/wac78/solver/matter')
import sympy as sp
from struct_common import t, r
E, cons = pickle.load(open('/home/sprite/outac78/work/explore1.pkl', 'rb'))
k = sp.symbols('k', positive=True)
x = sp.symbols('x', positive=True)
A, Aa, R, V = sp.symbols('A Aa R V')
dA, dAa, dR, dV = sp.symbols('dA dAa dR dV')
ddA, ddAa = sp.symbols('ddA ddAa')
al = sp.Function('alpha')(t, r); a = sp.Function('a')(t, r)
rho = sp.Function('rho')(t, r); v = sp.Function('v')(t, r)
xe = -r/t
# chain rule: f(t,r) = F(x), x = -r/t
xt, xr = sp.diff(xe, t), sp.diff(xe, r)
xtt, xtr, xrr = sp.diff(xe, t, 2), sp.diff(xe, t, r), sp.diff(xe, r, 2)
def rules(f, F, dF, ddF, scale=1):
    # f = scale(t) * F(x); returns dict of derivative substitutions
    d = {}
    d[sp.Derivative(f, t)] = dF*xt*scale + F*sp.diff(scale, t)
    d[sp.Derivative(f, r)] = dF*xr*scale
    d[sp.Derivative(f, (t, 2))] = (ddF*xt**2 + dF*xtt)*scale + 2*dF*xt*sp.diff(scale, t) + F*sp.diff(scale, t, 2)
    d[sp.Derivative(f, (r, 2))] = (ddF*xr**2 + dF*xrr)*scale
    d[sp.Derivative(f, t, r)] = (ddF*xt*xr + dF*xtr)*scale + dF*xr*sp.diff(scale, t)
    return d
dd = {}
dd.update(rules(al, A, dA, ddA))
dd.update(rules(a, Aa, dAa, ddAa))
dR2, ddR = sp.symbols('dR2 ddR')
dd.update(rules(rho, R, dR, ddR, scale=1/(4*sp.pi*t**2)))
dd.update(rules(v, V, dV, sp.Symbol('ddV')))
def sub(e):
    e = e.subs(dd)
    e = e.subs({al: A, a: Aa, rho: R/(4*sp.pi*t**2), v: V})
    e = e.subs(r, -x*t)
    return sp.simplify(e)
names = ['tt', 'tr', 'rr', 'thth', 'cons_t', 'cons_r']
S = {}
for nm, e in zip(names, list(E)+list(cons)):
    S[nm] = sub(e)
    print(nm, S[nm]); print()
pickle.dump(S, open('/home/sprite/outac78/work/explore2.pkl', 'wb'))
