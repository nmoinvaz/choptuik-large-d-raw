import json, sys
from flint import arb, arb_mat, ctx
ctx.prec = 600
O = "/home/nathan/Source/out-360s5"
def load(path, k, s):
    d = json.load(open(f"{path}/M5_k{k}_s{s}.json"))
    return arb(d["delta"]), arb_mat([[arb(arb(x).mid()) for x in r] for r in d["Dg"]])
k = int(sys.argv[1])
res = {}
for tag, path in (("old", f"{O}/fd"), ("new", f"{O}/fd18")):
    dl, Gp = load(path, k, 1); _, Gm = load(path, k, -1); d2, Gp2 = load(path, k, 2); _, Gm2 = load(path, k, -2)
    res[tag] = ((Gp - Gm) * (1 / (2 * dl)), (Gp2 - Gm2) * (1 / (4 * dl)), dl)
n = res["old"][0].nrows()
def mx(A, B):
    w = 0
    for i in range(n):
        for j in range(n):
            a = float(A[i, j].mid()); b = float(B[i, j].mid())
            if abs(a) > 1e-3 * 1e0:
                w = max(w, abs(a - b) / abs(a))
    return w
print("k", k, "deltas", res["old"][2].str(3), res["new"][2].str(3))
print("old c1 vs c2 (rel, entries |a|>1e-3):  %.2e" % mx(res["old"][0], res["old"][1]))
print("new c1 vs c2:                          %.2e" % mx(res["new"][0], res["new"][1]))
print("old c1 vs new c1:                      %.2e" % mx(res["old"][0], res["new"][0]))
print("old c1 vs new c2:                      %.2e" % mx(res["old"][0], res["new"][1]))
print("old c2 vs new c2:                      %.2e" % mx(res["old"][1], res["new"][1]))
