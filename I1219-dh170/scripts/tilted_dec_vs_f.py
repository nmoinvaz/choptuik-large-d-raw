#!/usr/bin/env python3
"""#1219: how far the formula moves between D_f = float(D) and the decimal of the string D on the tilted rows #1206 fitted (step1/tilted_points.csv).
    python3 -I tilted_dec_vs_f.py COEF.json TILTED.csv
Per row (D_dec - D_f)/ulp and |formula(D_dec) - formula(D_f)| / sigma; the max over the rows. Reported, not a rule.
"""
import csv
import json
import math
import sys

import mpmath as mp

mp.mp.dps = 60


def delta_at(c, ns, D):
    u = (2 * (mp.mpf(D) - 2) - (1 + ns)) / (1 - ns)
    x = 2 * (u - mp.sqrt(u * u - 1)) - 1
    t0, t1, s = mp.mpf(1), x, c[0] + c[1] * x
    for k in range(2, len(c)):
        t0, t1 = t1, 2 * x * t1 - t0
        s += c[k] * t1
    return s


j = json.load(open(sys.argv[1]))
c, ns = [mp.mpf(v) for v in j["c"]], mp.mpf(j["n_s_exact"])
worst = 0.0
for r in csv.DictReader(open(sys.argv[2])):
    f = float(r["D"])
    u = float((mp.mpf(r["D"]) - mp.mpf(f)) / mp.mpf(math.ulp(f)))
    q = float(abs(delta_at(c, ns, mp.mpf(r["D"])) - delta_at(c, ns, mp.mpf(f))) / mp.mpf(r["sigma"]))
    worst = max(worst, q)
    print(f"D {r['D']:>22s}  (D_dec - D_f)/ulp {u:+.3f}  sigma {float(r['sigma']):.1e}  formula shift {q:.3g} sigma")
print(f"max formula shift {worst:.3g} sigma")
