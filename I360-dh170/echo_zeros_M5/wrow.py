import sys, json
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/proof")
from flint import acb, arb, ctx
import certify_M as CM, certify_M2_lohner as C2, validated_int as VI
ctx.prec = CM.PREC
d = json.load(open(sys.argv[1]))
c, Q, q, var, w2, pdx = C2.load2(d["sets"])
cV, QV, qV = var; cW, QW, qW = w2
n = cV.nrows(); nd = n - 1
pidx = C2.pair_index(6)
print("n", n, "w =", c[nd].real.str(12))
print("V rows nd, cols 0..5:", [cV[nd, j].real.str(6, radius=False) for j in range(6)])
print("W05 row nd:", cW[nd, pidx[(0, 5)]].real.str(6, radius=False), " W55:", cW[nd, pidx[(5, 5)]].real.str(6, radius=False))
for (j, k) in [(0,1),(0,4),(0,5),(1,4),(4,5),(4,4),(5,5),(2,5)]:
    print((j, k), "W row nd", cW[nd, pidx[(j, k)]].real.str(6, radius=False), " max|W col| %.3e" % max(float(abs(cW[i, pidx[(j, k)]].real.mid())) for i in range(nd)))
print("pdx", [x.real.str(3) for x in pdx])
print("max|V0 col0| %.3e V5 %.3e" % (max(float(abs(cV[i,0].real.mid())) for i in range(nd)), max(float(abs(cV[i,5].real.mid())) for i in range(nd))))
