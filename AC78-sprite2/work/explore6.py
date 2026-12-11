import pickle
import sympy as sp
dRs, dVs, dA_rr, dAa_tt, C = pickle.load(open('/home/sprite/outac78/work/explore3.pkl', 'rb'))
k = sp.symbols('k', positive=True); x = sp.symbols('x', positive=True)
A, Aa, R, V = sp.symbols('A Aa R V')
z, q, w = sp.symbols('z q w', positive=True)
sub = {A: Aa*x/z}
def red(e):
    e = sp.simplify(e.subs(sub).subs(Aa, sp.sqrt(q)))
    e = sp.simplify(e.subs(R, w/x**2))
    return e
Lw = sp.simplify(w*(2 + x*red(dRs)/ (w/x**2)))   # w' = w(2 + x R_x/R) ; red(dRs) = R_x
LV = sp.simplify(x*red(dVs))
Dt = k*(1+V*z)**2 - (V+z)**2
print('D~ ?', sp.simplify(Dt))
# write L w = Nw/(Dt), L V = NV/Dt
Nw = sp.factor(sp.simplify(Lw*Dt)); NV = sp.factor(sp.simplify(LV*Dt))
print('Nw =', Nw); print('NV =', NV)
print('Lw*Dt expanded in q,w:'); print(sp.collect(sp.expand(sp.simplify(Lw*Dt*(1-V**2)*(1+k)) ), [q, w]))
