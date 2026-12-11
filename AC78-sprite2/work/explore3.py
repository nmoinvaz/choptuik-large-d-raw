import sys, pickle
import sympy as sp
S = pickle.load(open('/home/sprite/outac78/work/explore2.pkl', 'rb'))
k = sp.symbols('k', positive=True); x = sp.symbols('x', positive=True)
A, Aa, R, V, dA, dAa, dR, dV = sp.symbols('A Aa R V dA dAa dR dV')
t = sp.Symbol('t', real=True)
G2 = 1/(1-V**2)
dAa_tt = Aa*(1-Aa**2)/(2*x) + Aa**3*x*R*G2*(1+k*V**2)
dA_rr = A*((Aa**2-1)/(2*x) + Aa**2*x*R*G2*(V**2+k))
# check tt, rr
print(sp.simplify(S['tt'].subs(dAa, dAa_tt)), sp.simplify(S['rr'].subs(dA, dA_rr)))
C = (1-Aa**2)/(2*x) + Aa**2*x*R*G2*(1+k*V**2) + (1+k)*A*Aa*R*V*G2
dAa_tr = (1+k)*A*Aa**2*R*V*(-G2)   # from tr: dAa (V^2-1) = A Aa^2 R V (1+k)
print('tr:', sp.simplify(S['tr'].subs(dAa, dAa_tr)))
print('tt-tr difference / (Aa*C):', sp.simplify((dAa_tt - dAa_tr)/(Aa*C)))
fl = [S['cons_t']*4*sp.pi*t**3, S['cons_r']*4*sp.pi*t**3]
fl = [sp.simplify(f.subs({dAa: dAa_tt, dA: dA_rr})) for f in fl]
sol = sp.solve(fl, [dR, dV], dict=True)[0]
dRs = sp.factor(sp.simplify(sol[dR])); dVs = sp.factor(sp.simplify(sol[dV]))
print('dR =', dRs); print('dV =', dVs)
pickle.dump((dRs, dVs, dA_rr, dAa_tt, C), open('/home/sprite/outac78/work/explore3.pkl', 'wb'))
