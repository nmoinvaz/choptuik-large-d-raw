import os, sys, time
sys.path.insert(0, "/Users/nathan/Source/choptuik-1128d/solver/proof")
import certify_M as CM
from flint import arb, ctx
import json
M = int(sys.argv[1])
box = {3: "A_M_box_M3_1e-10.json", 5: "A_M_box_M5_1e-13.json"}[M]
p = json.load(open(os.path.join(CM.DATA, box)))["p"]
t = time.time()
g, Dg, steps = CM.numerics_point(M, p)
print("M", M, "sec", time.time() - t, "steps", steps, "|g|", max(abs(float(x.mid())) for x in g))
m = M + 1
ctx.prec = 512
from flint import arb_mat
x = arb_mat([[arb(Dg[i][j]) for j in range(m)] for i in range(m)]).solve(arb_mat([[arb(g[i])] for i in range(m)]))
print("newton step", [float(x[i, 0].mid()) for i in range(m)])
print("row max of Dg", [max(abs(float(Dg[i][j].mid())) for j in range(m)) for i in range(m)])
