"""T2 (a)'s first Newton step from the saved tangent selection rows (t2a_jaccheck.py) plus the gauge and phase rows
(centre series only, as t2_mms.py forms them): the full Jacobian's singular values, and dX = -J^-1 F against the known
offset X* - X.

    python3 t2a_newtonstep.py TANGENT.json D bits
"""
import json
import random
import sys

sys.path.insert(0, "/Users/nathan/Source/choptuik-1148/hp/trackb2")
import mpmath as mp
from flint import acb, acb_mat, arb, ctx

import path as PA
import t2_source as T

tg = json.load(open(sys.argv[1]))
D, bits = int(sys.argv[2]), int(sys.argv[3])
ctx.prec = bits
mp.mp.prec = bits
M, K0 = 8, 80
S = T.make_source(arb)
n = arb(D - 2)
th = [arb.pi() * i / M for i in range(M)]
Pst = [S["P"](arb(0), t, n) for t in th]
c0st = [S["c0"](arb(0), t, n) for t in th]
Dst = arb(T.CONSTS["Delta"])
Nu = 2 * M + 1
rnd = random.Random(1148)
s0 = arb("1e-20")
X = [p * (1 + arb(rnd.uniform(-1, 1)) * s0) for p in Pst]
X += [c * (1 + arb(rnd.uniform(-1, 1)) * s0) for c in c0st]
X += [Dst + s0]
X = [v.mid() for v in X]
Xs = Pst + c0st + [Dst]
eps = arb(2) ** (-(bits // 2))


def c_at_1(Xv):
    C = PA.FormS(n, Xv[2 * M], M, Xv[:M], Xv[M:2 * M], src=S).centre(K0)
    return [sum((ser[kk] for kk in range(len(ser))), acb(0)) for ser in C[2 * M:]]


c1 = c_at_1(X)
G = []
for u in range(Nu):
    Xp = list(X)
    e = eps * max(abs(float(X[u].mid())), 1.0)
    Xp[u] = X[u] + e
    G.append([(a - b) / e for a, b in zip(c_at_1(Xp), c1)])
f = lambda v: mp.mpf(v.mid().str(bits // 3, radius=False)) if isinstance(v, arb) else mp.mpf(v)  # noqa: E731
J = mp.matrix(Nu, Nu)
F = mp.matrix(Nu, 1)
for i in range(M):
    F[i] = mp.mpf(tg["F"][i])
    for u in range(Nu):
        J[i, u] = mp.mpf(tg["J"][i][u])
for i in range(M):
    F[M + i] = f(c1[i].real) - 1
    for u in range(Nu):
        J[M + i, u] = f(G[u][i].real)
F[2 * M] = sum(f(th[i].cos() * X[i]) for i in range(M))
for u in range(M):
    J[2 * M, u] = f(th[u].cos())
sv = mp.svd_r(J, compute_uv=False)
print("full J singular values: " + " ".join("%.2e" % float(v) for v in sv))
print("kappa_raw %.3e" % float(sv[0] / sv[Nu - 1]))
dX = mp.lu_solve(J, -F)
true = [f(a) - f(b) for a, b in zip(Xs, X)]
print("u   dX (Newton)        X* - X            ratio")
for u in range(Nu):
    print("%2d  %+.6e  %+.6e  %.6f" % (u, float(dX[u]), float(true[u]), float(dX[u] / true[u]) if true[u] != 0 else 0))
r = J * mp.matrix(true) + F
print("max|J (X* - X) + F| = %.3e (the linear model's miss), max|F| = %.3e" % (
    float(max(abs(v) for v in r)), float(max(abs(v) for v in F))))
for i in range(Nu):
    print("  row %2d: F %+.3e, J(X*-X) %+.3e" % (i, float(F[i]), float((J * mp.matrix(true))[i])))
