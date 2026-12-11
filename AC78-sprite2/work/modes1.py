import sys, pickle
sys.path.insert(0, '/home/sprite/wac78/solver/matter')
import sympy as sp
import fluid_css as fcs
from struct_common import t, r
res, syms = fcs.brute()
t_, r_, al, a, rho, v = syms
k = fcs.k
x, tau = sp.symbols('x tau')
A, Aa, R, V = sp.symbols('A Aa R V')
dA, dAa, dR, dV = sp.symbols('A_x a_x R_x V_x')
tA, tAa, tR, tV = sp.symbols('A_tau a_tau R_tau V_tau')
xe = -r/t
xt, xr = sp.diff(xe, t), sp.diff(xe, r)
tau_t = -1/t
def rules(f, F, dF, tF, scale=1):
    return {sp.Derivative(f, t): (tF*tau_t + dF*xt)*scale + F*sp.diff(scale, t),
            sp.Derivative(f, r): dF*xr*scale}
dd = {}
dd.update(rules(al, A, dA, tA)); dd.update(rules(a, Aa, dAa, tAa))
dd.update(rules(rho, R, dR, tR, scale=1/(4*sp.pi*t**2))); dd.update(rules(v, V, dV, tV))
names = ['tt', 'tr', 'rr', 'thth', 'cons_t', 'cons_r']
out = {}
for nm, e in zip(names, res):
    if nm == 'thth': continue
    e = e.subs(dd).subs({al: A, a: Aa, rho: R/(4*sp.pi*t**2), v: V}).subs(r, -x*t)
    out[nm] = sp.simplify(e)
    print(nm, 'free symbols', out[nm].free_symbols)
# solve: tt for a_x, rr for A_x, tr for a_tau, then cons for R_tau, V_tau
sol_ax = sp.solve(out['tt'], dAa)[0]
sol_Ax = sp.solve(out['rr'], dA)[0]
sol_at = sp.solve(out['tr'], tAa)[0]
print('a_x =', sp.factor(sol_ax)); print('A_x =', sp.factor(sol_Ax)); print('a_tau =', sp.factor(sol_at))
subs3 = {dAa: sol_ax, dA: sol_Ax, tAa: sol_at}
c1 = sp.simplify(out['cons_t'].subs(subs3)); c2 = sp.simplify(out['cons_r'].subs(subs3))
sol = sp.solve([c1, c2], [tR, tV], dict=True)[0]
RT = sp.factor(sp.simplify(sol[tR])); VT = sp.factor(sp.simplify(sol[tV]))
print('R_tau =', RT); print('V_tau =', VT)
# momentum constraint: a_tau + x a_x = tr RHS  -> H = x*sol_ax + sol_at... with a_tau as independent: keep
pickle.dump(dict(ax=sol_ax, Ax=sol_Ax, at=sol_at, RT=RT, VT=VT), open('/home/sprite/outac78/work/modes1.pkl', 'wb'))
