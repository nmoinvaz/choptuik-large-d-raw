#!/usr/bin/env python3
"""col_test.py CENTRE J M: nk_point.py's column bounds, printed column by column for low harmonics, where a small window's cut terms do not enter."""
import json
import sys
from fractions import Fraction

sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361s2box/solver/inner_conv")
from flint import arb  # noqa: E402

from nk_point import Point, kw  # noqa: E402

f, J, M = [v for v in sys.argv[1:] if not v.startswith("--")][:3]
D = json.load(open(f))["D"]
e = 1 / (Fraction(D) - 2)
pt = Point(arb(e.numerator) / e.denominator, Fraction(kw["rho"]), int(J), int(M), lambda *v: print(*v, flush=True))
full, w, Eh = pt.load(f)
pt.defect(pt.real(full), w, Eh, True, 5)
o = pt.bounds()
jj, mc = pt.mt.cols
z, errV = o["z"], o["errV"]
print(f"errf + errV.max {o['err']:.4f}; zw {o['zw']:.4f}; high {o['high']:.4f}")
for m in (1, 3, 5, 11, 21):
    for name, use in (("block", (jj <= pt.J) & (mc <= m)), ("next", (jj > pt.J) & (mc <= m))):
        k = max((i for i in range(len(z)) if use[i]), key=lambda i: z[i])
        print(f"mu <= {m:2d} {name:5s}: {z[k]:.4f} at j {jj[k]}, mu {mc[k]}, of which errV {errV[k]:.4f}")
