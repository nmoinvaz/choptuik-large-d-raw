"""green_check.py FIELD:COMP:ORDER ...: a second route to join2_radii's Green function (#89). The impulse is put into the VALUES of the horizon recurrence (size eps), the
whole join is formed again, and the difference over eps gives (a) the column norm at the weights 0.51 and 0.54, (b) the response of the join unknowns, |Y F_y G e|, which is the
zeta part of the finite inverse's series columns. Run from solver/factored_s. Args: state then impulses."""
import sys, time
import numpy as np
from flint import arb, arb_mat
import join2_krawczyk as K, join2_radii as Rr
K.setprec(1700)
z0, _ = K.load_z(sys.argv[1]); o = dict(ks="320", K="520")
Jn = K.make_join(o, "", tail=False); M = 3; L = 10
mid = lambda A: np.vectorize(lambda x: x.mid(), otypes=[object])(A)
t0 = time.time(); F0, J0, R, C = K.scaled_FJ(Jn, z0); base = {k: Jn.last[k] for k in "UVcX"}
Y = Rr.mid_mat(J0).inv(); nY = [sum((abs(Y[i, j]).upper() for j in range(L)), arb(0)) for i in range(L)]
print("base %.0f s; |Y| %s; row sums %s" % (time.time() - t0, max(nY).str(5, radius=False), " ".join(x.str(2, radius=False) for x in nY)), flush=True)
eps = arb(10) ** -200; orig = K.horizon
E = [("U.set(k, pscl(Qn, arb(1) / 2))", 'Qn = (Qn[0] + VINJ["Q"][k], Qn[1])', True), ("P = (Pv, Linv.dot(-r[1] - d))", 'P = (P[0] + VINJ["P"][k], P[1])', False),
     ("c.set(k + 1, pscl(s, 1 / (h[0] * (k + 1))))", 'c.set(k + 1, padd(c.get(k + 1), (VINJ["c"][k + 1], zeros(M, nt))))', False),
     ("X.set(k, (xv, Ainv.dot(rhs[1] - d)))", 'X.set(k, padd(X.get(k), (VINJ["X"][k], zeros(M, nt))))', False)]
inj = Rr._inject_src("horizon", E)
val = lambda S, k, i: S.v[k, i] if hasattr(S, "v") else S.get(k)[0][i]
for a in sys.argv[2:]:
    f, i, k = a.split(":"); i, k = int(i), int(k); t1 = time.time()
    V = {g: np.full((Jn.ks + 4, M), arb(0), dtype=object) for g in ("Q", "P", "c", "X")}; V[f][k, i] = eps; K.VINJ = V
    K.horizon = inj
    try: F1, _ = Jn.rows(z0, jac=False)
    finally: K.horizon = orig
    Ls = Jn.last; dif = lambda S, q, r: (val(Ls[S], q, r) - val(base[S], q, r)).mid() / eps
    fl = {"Q": lambda q, r: dif("U", q, r) - dif("V", q, r), "P": lambda q, r: dif("U", q, r) + dif("V", q, r), "c": lambda q, r: dif("c", q, r), "X": lambda q, r: dif("X", q, r)}
    out = []
    for rho in (arb("0.51"), arb("0.54")):
        best = max(((sum((abs(g(q, r)) * rho ** q for q in range(k, Jn.ks + 1)), arb(0)) / rho ** k).upper(), n, r) for n, g in fl.items() for r in range(M)); out.append("%s (%s%d)" % (best[0].str(5, radius=False), best[1], best[2]))
    dF = [((R[j] * F1[j] - F0[j]).mid() / eps / arb("0.51") ** k) for j in range(L)]
    dz = [sum((Y[r, j] * dF[j] for j in range(L)), arb(0)) for r in range(L)]
    print("%s: column norm at 0.51 %s, at 0.54 %s; |F_y G e| %s; |Y F_y G e| %s  [%.0f s]" % (a, out[0], out[1], max(abs(x).upper() for x in dF).str(5, radius=False), max(abs(x).upper() for x in dz).str(5, radius=False), time.time() - t1), flush=True)
