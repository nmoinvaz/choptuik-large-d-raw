#!/usr/bin/env python3
"""The walk's bar on a replan (t5's m404): a state re-solved on a new plan keeps its Delta within 1e-20.

    python3 replan_delta_check.py NEW.json STORED.json NEIGHBOUR.json

NEW.json is pilot.py --replan's result at a walk point, STORED.json the walk's result that made its start, NEIGHBOUR.json a
walk point at the next D. The bar |Delta(new) - Delta(stored)| <= 1e-20 is the walk's: its check reads Delta - Delta0, which
moves about 4e-11 per point, against a d6 bar of 5e-11, so a replan within 1e-20 cannot move it; replan_check.py's 1e-10 is
the M error's bar.
The control, always run: the same comparison against NEIGHBOUR.json must fail the bar. Delta from Delta_str, in Decimal.
Exit 0 when the bar passes and the control fails; 1 otherwise.
"""
import json
import sys
from decimal import Decimal, getcontext

getcontext().prec = 60
BAR = Decimal("1e-20")


def delta(path):
    return Decimal(json.load(open(path))["Delta_str"])


new, stored, other = (delta(p) for p in sys.argv[1:4])
d, c = abs(new - stored), abs(new - other)
ok, fired = d <= BAR, c > BAR
print(f"|Delta(new) - Delta(stored)| {float(d):.3e} (bar {BAR:.0e}): {'pass' if ok else 'FAIL'}")
print(f"control |Delta(new) - Delta(neighbour)| {float(c):.3e}: {'fails the bar, as it must' if fired else 'PASSES THE BAR: the check cannot fail'}")
sys.exit(0 if ok and fired else 1)
