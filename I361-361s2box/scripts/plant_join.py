#!/usr/bin/env python3
"""plant_join.py DIR CENTRE [options]: three planted sample records per variant for `nk_box.py join 0 1/10000 1 DIR 90 41 3 options`, from a D = 20002 point run's
numbers (logs/point20002_full.log): its norms, computed here from CENTRE, its near, high, wide and zw columns, R, |X'A|, and tau 0.035. The ellipse bounds are set to 1e-30,
so the box's values are the nodes' over cos(pi/6). The "center" records have R 1e-6 and the "inverse0" records a near column of 2."""
import json
import os
import sys
from fractions import Fraction

import numpy as np

sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361s2box/solver/inner_conv")
import nk_box  # noqa: E402
from flint import arb  # noqa: E402
from nk_point import Matrices, Norms, Point, kw  # noqa: E402

folder, centre = [v for v in sys.argv[1:] if not v.startswith("--")]
os.makedirs(folder, exist_ok=True)
e = Fraction(1, 20000)
pt = Point(arb(e.numerator) / e.denominator, Fraction(kw["rho"]), 90, 41, lambda *v: print(*v, flush=True))
full, w, Eh = pt.load(centre)
pt.defect(pt.real(full), w, Eh, True, 5)
pt.st.derivative_fields()
mt = Matrices(pt.st, 6, 3, 5, 8, pt.tol)
n = Norms(mt, extra=True).n
json.dump({"w": [json.load(open(centre))["omega"]]}, open(f"{folder}/poly.json", "w"))
np.save(f"{folder}/X.npy", np.zeros(1))
tag = np.array(nk_box.Box(Fraction(0), Fraction(1, 10000), 1, folder, 90, 41).tag())
ell = len(kw["ell"].split(","))
for name, own, R in (("", 0.6614, 3.77e-17), ("center", 0.6614, 1e-6), ("inverse0", 2.0, 3.77e-17)):
    for i in range(3):
        rec = dict(z=np.array([own]), zw=0.46, high=0.6601, wide=0.6111, R=R, tV=0.035, tF=0.0, XA=1.31e9, w0=mt.w0, e=mt.e0, n=np.array([n[v] for v in ("Y", "c", "W", "Z", "G", "E", "P", "Y1", "Z1", "R1")]), N=3, i=i, box=tag, own=own)
        if i == 1:
            rec["B"] = np.full((ell, 2), 1e-30)
        np.savez(f"{folder}/s3_{i}{name}.npz", **rec)
print("planted", tag[-1])
