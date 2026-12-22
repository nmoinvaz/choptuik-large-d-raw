"""Review test of join2_krawczyk's tail theorem: its bounds r_v (values) and r_t (tangents) at the solution must be at least the
actual sums of |S_k| R^k over the next orders of a longer series, and not absurdly far above. argv: h|c digits state [planted]"""
import sys, time
import numpy as np
import join2_krawczyk as jk
from flint import arb, ctx
which, digits, state = sys.argv[1], int(sys.argv[2]), sys.argv[3]
planted = len(sys.argv) > 4
jk.setprec(1700)
z, _ = jk.load_z(state)
M = 3
Jn = jk.Join("50", M, "0.7", ks=320, K=620, digits=digits)
t0 = time.time()
om = Jn.tp / z[3 * M]
if which == "h":
    K0, top, nt, R, R2 = 320, 440, M + 1, Jn.tl, "0.9"
    Qt = jk.zeros(M, nt)
    for i in range(M):
        Qt[i, i] = arb(2)
    U, V, c, G, X = jk.horizon(Jn.n, M, top, jk.Om(om, M), (2 * z[6:9], Qt), Jn.Do, Jn.De)
    L = dict(U=U, V=V, c=c, X=X)
    par = (Jn.n, list(z[6:9]), None, om)
    comps = [("Q", U.v - V.v, U.t - V.t), ("P", U.v + V.v, U.t + V.t), ("c", c.v, c.t), ("X", X.v, X.t)]
else:
    K0, top, nt, R, R2 = 620, 760, 2 * M + 1, Jn.xl, "0.76"
    pt, ct = jk.zeros(M, nt), jk.zeros(M, nt)
    for i in range(M):
        pt[i, i] = arb(1)
        ct[i, M + i] = arb(1)
    pp, mm, cc, bb = jk.centre(Jn.n, M, top, jk.Om(om, 2 * M), (z[0:3], pt), (z[3:6], ct), Jn.Do, Jn.De)
    L = dict(pp=pp, mm=mm, cc=cc, bb=bb)
    par = (Jn.n, list(z[0:3]), list(z[3:6]), om)
    comps = [("p", pp.v, pp.t), ("m", mm.v, mm.t), ("c", cc.v, cc.t), ("X", bb.v, bb.t)]
pw = [R ** k for k in range(top + 1)]
av = at = arb(0)
for name, v, t in comps:
    for i in range(M):
        s = sum((abs(v[k, i]).lower() * pw[k] for k in range(K0 + 1, top + 1)), arb(0)).lower()
        av = s if s > av else av
        for j in range(nt):
            s = sum((abs(t[k, i, j]).lower() * pw[k] for k in range(K0 + 1, top + 1)), arb(0)).lower()
            at = s if s > at else at
print(which, "actual tails over orders %d..%d: values %s tangents %s (%.0f s)" % (K0 + 1, top, av.str(4, radius=False), at.str(4, radius=False), time.time() - t0), flush=True)
if planted:
    av, at = av * arb("1e60"), at * arb("1e60")
(rv, rt, info), R2u, P = jk.th_tail_auto(which, L, par, K0, M, nt, R, R2, digits, Jn.th_prec)
print(which, "theorem: r_v %s r_t %s  R2 %.2f P %d  first image %s %s" % (rv.str(4, radius=False), rt.str(4, radius=False), R2u, P, info[0][2].str(4, radius=False), info[0][3].str(4, radius=False)))
print(which, "ratios bound/actual: values %s tangents %s (%.0f s)" % ((rv / av).str(3, radius=False), (rt / at).str(3, radius=False), time.time() - t0))
ok = bool(rv >= av) and bool(rt >= at)
print("PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
