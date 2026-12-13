#!/usr/bin/env python3
"""SIGMA for the next D of #1274 from measured (D, lam) pairs, in x = ln(D - 3), y = ln lam, rounded to 4 decimals.
Two pairs: linear through them. Three pairs: the quadratic through them (an interpolation when D_next lies inside
their D range; t5's rule of 2026-12-12: interpolate, never extrapolate past the last measured D, and keep
|lam - sigma| below 0.05). The script says which it is.

    python3 desk/next_sigma.py D1 lam1 D2 lam2 [D3 lam3] D_next
"""
import math
import sys
from decimal import Decimal

a = [Decimal(x) for x in sys.argv[1:]]
dn = a[-1]
pts = [(math.log(a[i] - 3), math.log(a[i + 1])) for i in range(0, len(a) - 1, 2)]
ds = [a[i] for i in range(0, len(a) - 1, 2)]
xn = math.log(dn - 3)
inside = min(ds) <= dn <= max(ds)
if len(pts) == 2:
    (x1, y1), (x2, y2) = pts
    s = (y2 - y1) / (x2 - x1)
    y = y2 + s * (xn - x2)
    how = f"linear, slope {s:.6f}"
else:
    y = 0.0
    for i, (xi, yi) in enumerate(pts):
        t = yi
        for j, (xj, _) in enumerate(pts):
            if j != i:
                t *= (xn - xj) / (xi - xj)
        y += t
    how = "quadratic (Lagrange)"
print(f"{how}; D {dn} is {'inside' if inside else 'OUTSIDE (an extrapolation)'} the measured D range; "
      f"lam at D {dn}: {math.exp(y):.6f}, SIGMA {math.exp(y):.4f}")
