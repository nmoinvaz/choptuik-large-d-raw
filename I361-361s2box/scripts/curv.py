#!/usr/bin/env python3
"""curv.py CENTRE J M: the second derivative's bound C of commit 1dde7ce1c (the nk_point.py beside this file) at a center, at the XA and r of a finished run."""
import json
import os
import sys
from fractions import Fraction

sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361s2box/solver/inner_conv")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flint import arb  # noqa: E402

import nk_point  # noqa: E402
from nk_point import Matrices, Norms, Point, kw  # noqa: E402

f, J, M = [v for v in sys.argv[1:] if not v.startswith("--")][:3]
D = json.load(open(f))["D"]
e = 1 / (Fraction(D) - 2)
pt = Point(arb(e.numerator) / e.denominator, Fraction(kw["rho"]), int(J), int(M), lambda *v: print(*v, flush=True))
full, w, Eh = pt.load(f)
pt.defect(pt.real(full), w, Eh, True, 5)
pt.st.derivative_fields()
mt = Matrices(pt.st, 6, 3, 5, 8, pt.tol)
n = Norms(mt, extra=True).n
XA, r = float(kw["XA"]), float(kw["r"])
C, r2 = pt.curvature(r, XA, n, mt.w0, mt.e0)
print(f"code {nk_point.__file__}; D {D}, XA {XA:.3e}, r {r:.2e}: C {C:.3e} at r2 {r2:.2f}")
