"""d1rich.py: the box's first variation (A['LV0'] midpoints) against Dg(p^) T from the finite-difference point files,
Richardson of the +-delta and +-2 delta means (error delta^4), directions k = 4 and 5. Plain mean and a planted 5e-9 on column 0 as controls."""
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
def Dg(k, s):
    d = json.load(open(f"fd/M5_k{k}_s{s}.json"))
    return arb_mat([[arb(x) for x in r] for r in d["Dg"]]) * Tm
LV0 = [[A["LV0"][i, j].mid() for j in range(m)] for i in range(m)]
def gap(D, j, scale=0):
    cm = max(abs(float(D[i, j].mid())) for i in range(m))
    f = 1 + (arb("5e-9") if scale and j == 0 else arb(0))
    return max(float(abs(arb(LV0[i][j]) - D[i, j] * f).mid()) for i in range(m)) / cm
res = {}
for k in (4, 5):
    m1 = (Dg(k, 1) + Dg(k, -1)) * arb("0.5"); m2 = (Dg(k, 2) + Dg(k, -2)) * arb("0.5")
    D0 = (m1 * 4 - m2) * (arb(1) / 3)
    for name, D, sc in (("plain mean", m1, 0), ("Richardson", D0, 0), ("Richardson, column 0 x (1 + 5e-9)", D0, 1)):
        print(f"k{k} {name:36s} column gaps /colmax: " + " ".join(f"{j}:{gap(D, j, sc):.2e}" for j in range(m)), flush=True)
        res[f"{k} {name}"] = [gap(D, j, sc) for j in range(m)]
json.dump(res, open("logs/d1rich_result.json", "w"))
