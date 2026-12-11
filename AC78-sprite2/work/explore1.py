import sys
sys.path.insert(0, '/home/sprite/wac78/solver/matter')
import sympy as sp
from struct_common import t, r, polar_areal, einstein_diag
k = sp.symbols('k', positive=True)
X, g, al, a, th, nv = polar_areal(2)
G = einstein_diag(X, g)
rho = sp.Function('rho')(t, r); v = sp.Function('v')(t, r)
Gam2 = 1/(1 - v**2)
Gm = sp.sqrt(Gam2)
p = k*rho
ut = [Gm/al, Gm*v/a, 0, 0]   # contravariant
ul = [g[i]*ut[i] for i in range(4)]
T = sp.zeros(4, 4)
for i in range(4):
    for j in range(4):
        T[i, j] = (rho+p)*ul[i]*ul[j] + (p*g[i] if i == j else 0)
E = [sp.simplify(G[i, j] - 8*sp.pi*T[i, j]) for (i, j) in [(0, 0), (0, 1), (1, 1), (2, 2)]]
for e in E: print(e)
# conservation: nabla_mu T^{mu nu}
D = 4
gi = [1/gg for gg in g]
Tup = sp.zeros(4, 4)
for i in range(4):
    for j in range(4):
        Tup[i, j] = (rho+p)*ut[i]*ut[j] + (p*gi[i] if i == j else 0)
sq = al*a*r**2*sp.sin(th[0])
Gam = [[[0]*4 for _ in range(4)] for _ in range(4)]
for a_ in range(4):
    for b_ in range(4):
        for c_ in range(4):
            val = 0
            if a_ == c_: val += sp.diff(g[a_], X[b_])
            if a_ == b_: val += sp.diff(g[a_], X[c_])
            if b_ == c_: val -= sp.diff(g[b_], X[a_])
            Gam[a_][b_][c_] = gi[a_]*val/2
cons = []
for nu in (0, 1):
    e = sum(sp.diff(sq*Tup[mu, nu], X[mu]) for mu in range(4))/sq
    e += sum(Gam[nu][mu][lam]*Tup[mu, lam] for mu in range(4) for lam in range(4))
    cons.append(sp.simplify(e))
for e in cons: print(e)
import pickle
pickle.dump((E, cons), open('/home/sprite/outac78/work/explore1.pkl', 'wb'))
