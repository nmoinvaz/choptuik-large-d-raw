"""A damped step along a run record's step: p_in + LAM (p_out - p_in) of one iteration, at 80 digits, printed as the
--p string for m7_zero_mp.py run (60 significant digits, as the runs write p_out).

    python3 damp.py RECORD IT LAM
"""
import json
import sys
from decimal import Decimal, getcontext

getcontext().prec = 80
rec, it, lam = sys.argv[1], int(sys.argv[2]), Decimal(sys.argv[3])
with open(rec) as fh:
    h = json.load(fh)["history"][it]
p0, p1 = [Decimal(x) for x in h["p_in"]], [Decimal(x) for x in h["p_out"]]
print(",".join(f"{a + lam * (b - a):.60g}" for a, b in zip(p0, p1)))
