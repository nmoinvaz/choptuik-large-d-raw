#!/usr/bin/env python3
"""Delta of two saved states and their difference (stop rule 2 of criteria.md): exit 1 when |A - B| > STOP.

    PYTHONPATH=SITE:HP python3 guess_dist.py A.npz B.npz [--stop=1.98e-7]
"""
import sys

import mpmath as mp

from octo_corrector import load_o

mp.mp.dps = 50
paths = [a for a in sys.argv[1:] if a.endswith(".npz")]
stop = mp.mpf(next((a.split("=")[1] for a in sys.argv[1:] if a.startswith("--stop=")), "1.98e-7"))


def delta(p):
    z, m = load_o(p)
    return sum((mp.mpf(float(z[q][-1])) for q in range(len(z))), mp.mpf(0)), m.get("D_str")


(a, da), (b, db) = delta(paths[0]), delta(paths[1])
d = a - b
print(f"A {paths[0]} (D {da}) Delta {mp.nstr(a, 40)}")
print(f"B {paths[1]} (D {db}) Delta {mp.nstr(b, 40)}")
print(f"A - B = {mp.nstr(d, 5)}; stop {mp.nstr(stop, 3)}: {'STOP' if abs(d) > stop else 'inside'}")
sys.exit(1 if abs(d) > stop else 0)
