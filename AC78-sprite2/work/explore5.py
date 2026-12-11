import sys, pickle
sys.path.insert(0, '/home/sprite/wac78/solver/matter')
import sympy as sp
from struct_common import t, r
E, cons = pickle.load(open('/home/sprite/outac78/work/explore1.pkl', 'rb'))
al = sp.Function('alpha')(t, r)
for i, c in enumerate(cons):
    co = sp.simplify(sp.diff(c, sp.Derivative(al, t)))
    print(i, 'coef of alpha_t:', co)
    print(' has alpha_tt, a_tt, alpha_rt?:', c.has(sp.Derivative(al, (t, 2))), c.has(sp.Derivative(al, t, r)))
