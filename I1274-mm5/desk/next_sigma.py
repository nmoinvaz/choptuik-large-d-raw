#!/usr/bin/env python3
"""SIGMA for the next D of #1274: ln lam linear in ln(D - 3) through the last two (D, lam) pairs, evaluated at the
next D, rounded to 4 decimals. The first pair is the pilot's D 3.044375, lam 6.331729147993894.

    python3 desk/next_sigma.py D_prev2 lam_prev2 D_prev1 lam_prev1 D_next
"""
import math
import sys
from decimal import Decimal

d1, l1, d2, l2, dn = (Decimal(a) for a in sys.argv[1:6])
slope = (math.log(l2) - math.log(l1)) / (math.log(d2 - 3) - math.log(d1 - 3))
ln_next = math.log(l2) + slope * (math.log(dn - 3) - math.log(d2 - 3))
print(f"slope {slope:.6f}, lam at D {dn}: {math.exp(ln_next):.6f}, SIGMA {math.exp(ln_next):.4f}")
