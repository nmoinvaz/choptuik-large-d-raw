import pickle
import sympy as sp
dRs, dVs, dA_rr, dAa_tt, C = pickle.load(open('/home/sprite/outac78/work/explore3.pkl', 'rb'))
k = sp.symbols('k', positive=True); x = sp.symbols('x', positive=True)
A, Aa, R, V = sp.symbols('A Aa R V')
z, q = sp.symbols('z q', positive=True)   # q = Aa^2
G2 = 1/(1-V**2)
sub = {A: Aa*x/z}
def red(e):
    e = sp.simplify(e.subs(sub))
    return e
dR = red(dRs); dV = red(dVs)
print('dR:', sp.factor(dR)); print('dV:', sp.factor(dV))
# z' / z
dz = z*(dAa_tt/Aa + 1/x - dA_rr/A)
print('dz:', sp.factor(sp.simplify(dz.subs(sub))))
print('C:', sp.factor(sp.simplify(C.subs(sub))))
