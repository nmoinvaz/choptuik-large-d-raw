import pickle, sympy as sp
dRs, dVs, dA_rr, dAa_tt, C = pickle.load(open('/home/sprite/outac78/work/explore3.pkl', 'rb'))
k = sp.symbols('k', positive=True); x = sp.symbols('x', positive=True)
A, Aa, R, V = sp.symbols('A Aa R V'); z, q, w = sp.symbols('z q w', positive=True)
def red(e): return sp.simplify(sp.simplify(e.subs({A: Aa*x/z}).subs(Aa, sp.sqrt(q))).subs(R, w/x**2))
Dt = k*(1+V*z)**2 - (V+z)**2
Lw = sp.simplify(w*(2 + x*red(dRs)*x**2/w)); LV = sp.simplify(x*red(dVs))
Nw = sp.expand(sp.simplify(Lw*Dt)); NV = sp.expand(sp.simplify(LV*Dt*2*(1+k)))
# organize by powers of q,w
for nm, N in (('Nw', Nw), ('NV*2(1+k)', NV)):
    P = sp.Poly(N, q, w)
    print(nm)
    for mon, co in P.terms():
        print('  q^%d w^%d :' % mon, sp.factor(co))
