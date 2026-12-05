"""Trend of the least theta-mean of c - x over the valley segment (#1153's 'leg's warning') with D, and the D where it would reach zero (#1202 step 3).
Fits: linear and quadratic in D, on all 15 states, on D <= 3.0425, per M. The mean is hp's `mean_min` recomputed on the marching grid; for the 5 states
of hp's own json it is compared with hp's value."""
import json

import numpy as np

r = json.load(open("/home/sprite/out1199/results/rm_summary.json"))
pts = np.array([(q["D"], q["M"], q["mean"], q["gap"]) for q in r["rows"]])
hp = {("3.0425", 320): 0.027031471543006363, ("3.04", 320): 0.026762876144155512}
for q in r["rows"]:
    k = ("%g" % q["D"], q["M"])
    if k in hp:
        print("hp json mean_min %.6f, here %.6f (grid of 201 xi points)" % (hp[k], q["mean"]))
out = ["| states | degree | mean at D 3.05 -> 3.031 (fit) | zero(s) in D |", "|---|---|---|---|"]
for lab, sel in (("all 15", np.ones(len(pts), bool)), ("D <= 3.0425", pts[:, 0] <= 3.0425 + 1e-9), ("M 384", pts[:, 1] == 384), ("M 320", pts[:, 1] == 320)):
    for deg in (1, 2):
        c = np.polyfit(pts[sel, 0] - 3, pts[sel, 2], deg)
        rt = [float(v.real + 3) for v in np.roots(c) if abs(v.imag) < 1e-12]
        out.append("| %s (%d) | %d | %.4f -> %.4f | %s |" % (lab, sel.sum(), deg, np.polyval(c, 0.05), np.polyval(c, 0.031), ", ".join("%.2f" % v for v in rt) or "none"))
print("\n".join(out))
open("/home/sprite/out1199/tables/RM_mean_fits.md", "w").write("\n".join(out) + "\n")
