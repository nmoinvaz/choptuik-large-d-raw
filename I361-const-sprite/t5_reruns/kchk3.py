import sys
sys.path.insert(0, ".")
import route3_const_interval as R
from flint import ctx
LU = R.LU
ctx.prec = 200
wb, C, res = R.consts_ball(0, 300, 1, 200)
LU.omega = lambda: wb
M = LU.MyCrude(149, C, "mine")
for nu in range(3, 150, 2):
    M.order(nu)
base = dict(X=M.X, vs=M.vs, eps=M.eps, Q=getattr(M, "Q", {}))
def small(b):
    R.patch(wb, C, b)
    lo, hi = 3.0, 6.0
    for _ in range(14):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if LU.closes(mid, "mine")[0] else (mid, hi)
    return hi
b2 = R.base_ball(149, C, wb, 1)
print("smallest K, base from MyCrude:", small(base), " base with the rigorous Psi:", small(b2))
for m in (3, 5, 7, 9):
    print(m, "X rigorous / MyCrude", float(b2["X"][m]) / float(M.X[m]))
