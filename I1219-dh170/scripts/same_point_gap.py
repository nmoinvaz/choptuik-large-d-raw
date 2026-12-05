#!/usr/bin/env python3
"""#1219: the band rows against the #1206 formulas at the SAME D, the decimal of the string (the band's own point), in units of the row's E.
    python3 -I same_point_gap.py BAND.csv COEF1.json [COEF2.json ...] [--rows=D,D,...]
"""
import csv
import json
import os
import sys

import mpmath as mp

mp.mp.dps = 60
opt = dict(a.lstrip("-").split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
pos = [a for a in sys.argv[1:] if not a.startswith("--")]


def delta_at(c, ns, D):
    u = (2 * (mp.mpf(D) - 2) - (1 + ns)) / (1 - ns)
    x = 2 * (u - mp.sqrt(u * u - 1)) - 1
    t0, t1, s = mp.mpf(1), x, c[0] + c[1] * x
    for k in range(2, len(c)):
        t0, t1 = t1, 2 * x * t1 - t0
        s += c[k] * t1
    return s


band = {r["D"]: r for r in csv.DictReader(open(pos[0]))}
files = [(os.path.basename(p).replace("formula_cut_refit_ns-18.2_", "").replace(".json", ""), json.load(open(p))) for p in pos[1:]]
print(f"{'D':>20s} {'E':>9s} " + " ".join(f"{n[:13]:>13s}" for n, _ in files) + "   (band Delta - formula, both at the decimal D, in E)")
for D in opt["rows"].split(","):
    b = band[D]
    E = float(b["E"])
    print(f"{D:>20s} {E:9.2e} " + " ".join(f"{float((mp.mpf(b['Delta']) - delta_at([mp.mpf(v) for v in j['c']], mp.mpf(j['n_s_exact']), mp.mpf(D))) / E):+13.4g}" for _, j in files))
