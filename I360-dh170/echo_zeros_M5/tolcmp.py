import json, sys
from flint import arb, arb_mat, ctx
ctx.prec = 600
O = "/home/nathan/Source/out-360s5"
k = int(sys.argv[1]); a, b = sys.argv[2], sys.argv[3]
def quo(d):
    P = json.load(open(f"{O}/{d}/M5_k{k}_s1.json")); Mi = json.load(open(f"{O}/{d}/M5_k{k}_s-1.json"))
    dl = arb(P["delta"])
    return [[(arb(P["Dg"][i][j]) - arb(Mi["Dg"][i][j])) / (2 * dl) for j in range(len(P["Dg"][0]))] for i in range(len(P["Dg"]))], P["sec"], sum(P["steps"])
A, ta, sa = quo(a); B, tb, sb = quo(b)
n = len(A)
colmax = [max(abs(float(A[i][j].mid())) for i in range(n)) for j in range(n)]
rel = [[abs(float((A[i][j] - B[i][j]).mid())) / colmax[j] for j in range(n)] for i in range(n)]
print(f"k {k}: {a} {sa} steps {ta:.0f} s;  {b} {sb} steps {tb:.0f} s")
print("max |quotient difference| / column max: %.2e" % max(max(r) for r in rel))
print("per column:", " ".join("%.1e" % max(rel[i][j] for i in range(n)) for j in range(n)))
