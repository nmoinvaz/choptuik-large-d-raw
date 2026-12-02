"""Check of T2's Jacobian (#1148, after (a) failed at its first Newton step): the selection rows' derivatives from
path.run's tangent propagation, against forward differences of whole paths, at (a)'s start (seed 1148, s = 1e-20).

    python3 t2a_jaccheck.py tangent D bits OUT.json     the rows and the tangent Jacobian's selection rows
    python3 t2a_jaccheck.py fd D bits h u1,u2,... OUT.json   (F(X + h |X_u| e_u) - F(X)) / (h |X_u|) for each u

Unknowns: u = 0..M-1 P_i, M..2M-1 c0_i, 2M Delta (t2_mms.py's order). The paths use t2_mms.py's settings (k 20, eta 0.15,
K0 80, xi1 0.2, phi0 5 pi/8, r_c 0.7 n/998).
"""
import json
import random
import sys
import time

sys.path.insert(0, "/Users/nathan/Source/choptuik-1148/hp/trackb2")
from flint import acb, acb_mat, arb, ctx

import path as PA
import t2_source as T

mode, D, bits = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
ctx.prec = bits
M, k, eta, K0 = 8, 20, 0.15, 80
S = T.make_source(arb)
n = arb(D - 2)
th = [arb.pi() * i / M for i in range(M)]
Pst = [S["P"](arb(0), t, n) for t in th]
c0st = [S["c0"](arb(0), t, n) for t in th]
Dst = arb(T.CONSTS["Delta"])
x0 = arb("0.2") * n.sqrt()
phi0 = 5 * arb.pi() / 8
rc = 0.7 * (D - 2) / 998
Nu = 2 * M + 1
rnd = random.Random(1148)
s0 = arb("1e-20")
X = [p * (1 + arb(rnd.uniform(-1, 1)) * s0) for p in Pst]
X += [c * (1 + arb(rnd.uniform(-1, 1)) * s0) for c in c0st]
X += [Dst + s0]
X = [v.mid() for v in X]


def rows(y):
    return [(y[i] + y[M + i]).imag for i in range(M)]


def path(Xv, tangent=None):
    model = PA.FormS(n, Xv[2 * M], M, Xv[:M], Xv[M:2 * M], src=S)
    return model, PA.run(model, x0, phi0, sign=1, rc=rc, k=k, eta=eta, K0=K0, tangent=tangent)


def s(v):
    return v.mid().str(40, radius=False)


t = time.time()
if mode == "tangent":
    eps = arb(2) ** (-(bits // 2))
    model = PA.FormS(n, X[2 * M], M, X[:M], X[M:2 * M], src=S)
    C = model.centre(K0)
    Cp = []
    for u in range(Nu):
        Xp = list(X)
        e = eps * max(abs(float(X[u].mid())), 1.0)
        Xp[u] = X[u] + e
        Cp.append((PA.FormS(n, Xp[2 * M], M, Xp[:M], Xp[M:2 * M], src=S).centre(K0), e))

    def csum(Cs, x):
        out = []
        for ser in Cs:
            v, xp = acb(0), acb(1)
            for kk in range(len(ser)):
                v += ser[kk] * xp
                xp *= x
            out.append(v)
        return out

    def C_t(x):
        b = csum(C, x)
        cols = [[(a - c) / e for a, c in zip(csum(Cu, x), b)] for Cu, e in Cp]
        return acb_mat(len(b), Nu, [PA.mid(cols[u][r]) for r in range(len(b)) for u in range(Nu)])

    def mk(mdl):
        dD = X[2 * M] * eps
        return PA.FormS(n, X[2 * M] + dD, M, X[:M], X[M:2 * M], src=S), 2 * M, dD

    y, st, ex = PA.run(model, x0, phi0, sign=1, rc=rc, k=k, eta=eta, K0=K0, tangent=(C_t, mk))
    Tm = ex["tangent"]
    out = dict(F=[s(v) for v in rows(y)], J=[[s((Tm[i, u] + Tm[M + i, u]).imag) for u in range(Nu)] for i in range(M)])
else:
    h = arb(sys.argv[4])
    us = [int(v) for v in sys.argv[5].split(",")]
    _, (y, st, _) = path(X)
    F0 = rows(y)
    out = dict(F=[s(v) for v in F0], h=sys.argv[4], cols={})
    for u in us:
        Xp = list(X)
        e = h * max(abs(float(X[u].mid())), 1.0)
        Xp[u] = (X[u] + e).mid()
        _, (yp, _, _) = path(Xp)
        out["cols"][str(u)] = [s((a - b) / e) for a, b in zip(rows(yp), F0)]
        print("column %d done, %.0f s" % (u, time.time() - t))
        sys.stdout.flush()
out.update(D=D, bits=bits, mode=mode, time_s=round(time.time() - t, 1), stats={q: st.get(q) for q in
                                                                                 ("steps", "series", "newton", "halvings", "unconverged")})
json.dump(out, open(sys.argv[-1], "w"), indent=1)
print("%s done, %.0f s" % (mode, time.time() - t))
