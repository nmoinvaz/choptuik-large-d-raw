"""d1cmp.py: the box's first variation at the centre (A['LV0'] midpoints, columns of Dgt) against Dg(p^) T from the finite-difference
point files (the mean of the +- points of one inner direction: error O(delta^2), delta 1e-22), column by column, with the
two inner directions' means compared to each other as the noise level."""
import sys, json
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/proof")
import numpy as np
import certify_M2 as C2, certify_M as CM, certify_M2_fd as CFD
from flint import arb, arb_mat, ctx
bx = json.load(open("/home/nathan/Source/choptuik-360s5/solver/proof/data/A_M2_box_M5_s2b_1e-16.json"))
M = 5; m = 6
A = C2.assemble(bx)
ctx.prec = CM.KPREC
_, T = CFD.chart1("/home/nathan/Source/choptuik-360s5/solver/proof/data/A_M_refine_M5_s2b.json", False, M)
Tm = arb_mat(T)
def Dgt_mean(k):
    out = []
    for s in (1, -1):
        d = json.load(open(f"fd/M5_k{k}_s{s}.json"))
        out.append(arb_mat([[arb(x) for x in r] for r in d["Dg"]]) * Tm)
    return (out[0] + out[1]) * arb("0.5")
D4, D5 = Dgt_mean(4), Dgt_mean(5)
LV0 = np.array([[float(A["LV0"][i, j].mid()) for j in range(m)] for i in range(m)])
for name, D in (("k4 mean", D4), ("k5 mean", D5)):
    Dn = np.array([[float(D[i, j].mid()) for j in range(m)] for i in range(m)])
    print(name, "column j: max_i |LV0 - Dgt| / max_i |Dgt|   ", " ".join("%d:%.2e" % (j, np.max(np.abs(LV0[:, j] - Dn[:, j])) / np.max(np.abs(Dn[:, j]))) for j in range(m)))
Dn4 = np.array([[float(D4[i, j].mid()) for j in range(m)] for i in range(m)]); Dn5 = np.array([[float(D5[i, j].mid()) for j in range(m)] for i in range(m)])
print("k4 mean vs k5 mean", " ".join("%d:%.2e" % (j, np.max(np.abs(Dn4[:, j] - Dn5[:, j])) / np.max(np.abs(Dn4[:, j]))) for j in range(m)))
print("per row, column 0 and 1: Dgt mean(k4) , mean(k5), rel diff;  also s=+1 vs s=-1 within k4 (the O(delta) term), and k4 s=+1 vs k5 s=+1")
Dp = {}
for k in (4, 5):
    for s in (1, -1):
        d = json.load(open(f"fd/M5_k{k}_s{s}.json")); Dp[(k, s)] = np.array([[float((arb_mat([[arb(x) for x in r] for r in d["Dg"]]) * Tm)[i, j].mid()) for j in range(m)] for i in range(m)])
for j in (0, 1):
    cm = np.max(np.abs(Dn4[:, j]))
    print(f" col {j}: |k4 s+1 - k4 s-1|/colmax {np.max(np.abs(Dp[(4,1)][:, j] - Dp[(4,-1)][:, j]))/cm:.2e}  |k5 s+1 - k5 s-1| {np.max(np.abs(Dp[(5,1)][:, j] - Dp[(5,-1)][:, j]))/cm:.2e}  "
          f"|k4 s+1 - k5 s+1| {np.max(np.abs(Dp[(4,1)][:, j] - Dp[(5,1)][:, j]))/cm:.2e}  |k4 s-1 - k5 s-1| {np.max(np.abs(Dp[(4,-1)][:, j] - Dp[(5,-1)][:, j]))/cm:.2e}")
for k in (4, 5):
    print(" steps k%d s+1" % k, json.load(open(f"fd/M5_k{k}_s1.json"))["steps"], " s-1", json.load(open(f"fd/M5_k{k}_s-1.json"))["steps"])
