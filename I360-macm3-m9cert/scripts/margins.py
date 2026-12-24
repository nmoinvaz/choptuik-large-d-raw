"""margins.py REPO M7_BOX.json... --m9=check.json,chart.json [--mutate=noY]   (REPO: the checkout)

What the interval test multiplies q and V0 by. From stored M = 7 box runs: the end radii of q, V0 and W, the
size of Y l (Y the inverse of the midpoint of l V0, l the jump rows), I - Y l V0 and Y l W split into midpoint and
radius. For M = 9, with no box run: Y = (Dg T)^-1 from the check record and the chart. --mutate=noY leaves Y out
(Y = 1) and must change the M = 7 check |Y g| = the krawczyk log's (exit 1)."""
import json
import os
import sys

repo = sys.argv[1]
sys.path.insert(0, os.path.join(repo, "solver", "proof"))
import certify_M as CM
import certify_M2 as C
import certify_M2_lohner as L2
from flint import arb, arb_mat, ctx

mutate = "--mutate=noY" in sys.argv
m9 = next((a[5:].split(",") for a in sys.argv if a.startswith("--m9=")), None)


def up(x):
    return float(abs(x).upper())


def ynorm(Y, ell):
    Yl = Y * ell
    return [sum(up(Yl[i, j]) for j in range(Yl.ncols())) for i in range(Yl.nrows())]


bad = 0
box_yl = None
for f in [a for a in sys.argv[2:] if not a.startswith("--")]:
    bx = json.load(open(f))
    A = C.assemble(bx)
    ctx.prec = CM.KPREC
    m = bx["M"] + 1
    if mutate:
        A["Y"] = arb_mat([[arb(int(i == j)) for j in range(m)] for i in range(m)])
    c, Q, q, var, w2, pdx = L2.load2(bx["sets"])
    widths = [float(bx["h"])] * 2 + [float(bx["w"][(i // 2) % len(bx["w"])]) for i in range(bx["M"] - 1)]
    LV0 = A["LV0"]
    print(f"{os.path.basename(f)}: M = {bx['M']} h = {bx['h']} w = {bx['w']}")
    print(f"  end: max|q| {max(up(x) for x in q):.3e}  max rad q {max(float(x.rad()) for x in q):.3e}")
    yl = box_yl = ynorm(A["Y"], A["ell"])
    print("  |Y l| row sums:       " + " ".join(f"{v:.1e}" for v in yl))
    Yg = [up(x) for x in CM.apply_set(A["Y"] * A["ell"], c, Q, q)]
    print("  |Y g| / width:        " + " ".join(f"{v / w:.1e}" for v, w in zip(Yg, widths)))
    mm = [[(1 if i == j else 0) - A["G1"][i][j] for j in range(m)] for i in range(m)]
    print("  I - Y l V0, mid h/w:  " + " ".join(f"{sum(abs(float(mm[i][j].mid())) * widths[j] for j in range(m)) / widths[i]:.1e}" for i in range(m)))
    print("  I - Y l V0, rad h/w:  " + " ".join(f"{sum(float(mm[i][j].rad()) * widths[j] for j in range(m)) / widths[i]:.1e}" for i in range(m)))
    g2m = max(abs(float(x.mid())) for r in A["G2"] for x in r)
    g2r = max(float(x.rad()) for r in A["G2"] for x in r)
    print(f"  Y l W: largest |mid| {g2m:.3e}, largest radius {g2r:.3e}")
    if bx["h"] == "1e-15" and not (0.5 < (Yg[2] / widths[2]) / 1.3e-11 < 2):
        print("  CHECK FAIL: |Y g|/w of row 3 is not the krawczyk log's 1.3e-11")
        bad = 1

def from_records(M, pair):
    rec, ch = json.load(open(pair[0])), json.load(open(pair[1]))
    ctx.prec = CM.KPREC
    Cm = [[arb(x) for x in r] for r in ch["C"]]
    D = arb_mat([[arb(x) for x in r] for r in rec["history"][-1]["Dg"]]) * arb_mat(CM.T_matrix(Cm, M))
    Y = arb_mat([[arb(D[i, j].mid()) for j in range(M + 1)] for i in range(M + 1)]).inv()
    return ynorm(Y, CM.jump_rows(C.CS.SysM(M)))


data = os.path.join(repo, "solver", "proof", "data")
if m9:
    y7 = from_records(7, [os.path.join(data, "M7_zero_mp_check_r0.15_x0.15.json"),
                          os.path.join(data, "A_M2_chart_M7_r0.15_x0.15.json")])
    print("M = 7: |Y l| from the records: " + " ".join(f"{v:.1e}" for v in y7))
    if not all(0.9 < a / b < 1.1 for a, b in zip(y7, box_yl)):
        print("  CHECK FAIL: not the box run's |Y l|")
        bad = 1
    print("M = 9: |Y l| from the records: " + " ".join(f"{v:.1e}" for v in from_records(9, m9)))
print("FAIL" if bad else "PASS")
sys.exit(bad)
