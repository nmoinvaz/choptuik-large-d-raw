# exact (arb, 300 bits) Schur complement of the float64 Dg at history[-1] of a refine file; compares with plan()'s float64 path
import json, sys, numpy as np
from flint import arb, arb_mat, ctx
ctx.prec = 300
d = json.load(open(sys.argv[1])); M = d["M"]; rec = d["history"][-1]
D = np.array([[float(arb(x).mid()) for x in r] for r in rec["Dg"]])
o, H = [0, 1], list(range(2, M + 1))
def blk(r, c): return arb_mat([[arb(float(D[i, j])) for j in c] for i in r])
Doo, DoH, DHo, DHH = blk(o, o), blk(o, H), blk(H, o), blk(H, H)
Sx = Doo - DoH * DHH.inv() * DHo
Sf = np.array([[float(Sx[i, j].mid()) for j in range(2)] for i in range(2)])
print("exact S (rounded once to float64):", Sf.tolist(), "radius max", max(float(Sx[i, j].rad()) for i in range(2) for j in range(2)))
print("exact S singular values:", np.linalg.svd(Sf, compute_uv=False))
DHHf, DHof, DoHf, Doof = D[np.ix_(H, H)], D[np.ix_(H, o)], D[np.ix_(o, H)], D[np.ix_(o, o)]
L = DoHf @ np.linalg.inv(DHHf); S = Doof - L @ DHof
print("float64 plan() path S sv:", np.linalg.svd(S, compute_uv=False), "numpy", np.__version__)
print("|DHo| max %.3e, |L DHo| max %.3e, |Doo| max %.3e" % (np.abs(DHof).max(), np.abs(L @ DHof).max(), np.abs(Doof).max()))
