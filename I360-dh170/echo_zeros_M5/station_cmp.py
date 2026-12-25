"""station_cmp.py BOXJSON FD_DIR STATION_INDEX [PREFIX]: compare the box's W_05, V_0, V_5, y with the Richardson differences of the FD points.
FD points fd_station files PREFIX{-2,-1,1,2}.json, station index i. V in chart = Wm T (T from certify_M2_fd.chart1). Control: FD W scaled 1 + 5e-9."""
import sys, json
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/proof")
import numpy as np
from flint import acb, arb, arb_mat, acb_mat, ctx
import certify_M as CM, certify_M2_fd as FD
ctx.prec = 320
box = json.load(open(sys.argv[1])); pre = sys.argv[2]; si = int(sys.argv[3])
ctx.prec = CM.KPREC
pstr, T = FD.chart1("/home/nathan/Source/choptuik-360s5/solver/proof/data/A_M_refine_M5_s2b.json", False, 5)
Tm = arb_mat(T)
ctx.prec = 320
def pz(s):
    a, b = s.split(","); return acb(arb(a), arb(b))
def load(sg):
    d = json.load(open(f"{pre}{sg}.json"))
    st = d["stations"][si]
    n = len(st["y"])
    y = [pz(s) for s in st["y"]]
    W = acb_mat([[pz(st["W"][i][j]) for j in range(6)] for i in range(n)])
    # chart V = Wm T on real and imaginary parts
    VR = arb_mat([[W[i, j].real for j in range(6)] for i in range(n)]) * Tm
    VI_ = arb_mat([[W[i, j].imag for j in range(6)] for i in range(n)]) * Tm
    V = lambda k: [acb(VR[i, k].mid(), VI_[i, k].mid()) for i in range(n)]
    return y, V(0), V(5), (st["leg"], st["t"], st["steps_leg"])
P = {sg: load(sg) for sg in (-2, -1, 1, 2)}
delta = arb("1e-22")
n = len(box["y"])
def mean(sg, idx):
    return [(P[sg][idx][i] + P[-sg][idx][i]) / 2 for i in range(n)]
def rich_mean(idx):
    return [(4 * a - b) / 3 for a, b in zip(mean(1, idx), mean(2, idx))]
def rich_der(idx):
    return [(8 * (P[1][idx][i] - P[-1][idx][i]) - (P[2][idx][i] - P[-2][idx][i])) / (12 * delta) for i in range(n)]
W05fd = rich_der(1)
W50fd = rich_der(2)
bx = lambda key: [pz(s) for s in box[key]]
def gap(a, b, scale=None):
    sc = max(float(abs(x).upper()) for x in b) if scale is None else scale
    return max(float(abs(x - y).upper()) for x, y in zip(a, b)) / sc
print("stations: box leg", box["leg"], "t", box["t"], "steps_leg", box["steps_leg"], "| FD", [P[s][3] for s in (-2, -1, 1, 2)])
yfd = rich_mean(0)
print(f"y      gap/max|y|    {gap(bx('y'), [acb(x) for x in yfd]):.2e}")
print(f"V_0    gap/max|V_0|  {gap(bx('V0'), rich_mean(1)):.2e}")
print(f"V_5    gap/max|V_5|  {gap(bx('V5'), rich_mean(2)):.2e}")
print(f"W_05   (box) vs d V_0 / dx_5 (FD): gap/max|W_05|  {gap(bx('W05'), W05fd):.2e}")
print(f"W_50   (box W_05) vs d V_5 / dx_5 ... is W_55, not compared")
sc = [x * (1 + arb("5e-9")) for x in W05fd]
print(f"control: FD W_05 scaled 1 + 5e-9: gap {gap(bx('W05'), sc):.2e}  (box W_05 vs FD scaled, if FD = box then 5e-9)")
sc = [x * (1 + arb("5e-9")) for x in bx('W05')]
print(f"control: box W_05 scaled 1 + 5e-9 vs FD: gap {gap(sc, W05fd):.2e}")
w = np.array([float(abs(x).mid()) for x in bx('W05')])
rel = [float(abs(a - b).upper()) / (float(abs(b).upper()) + 1e-300) for a, b in zip(bx('W05'), W05fd)]
big = np.argsort(-w)[:6]
print("largest |W_05| rows: row, |W_05|, relative gap:", [(int(i), f"{w[i]:.2e}", f"{rel[i]:.2e}") for i in big])
