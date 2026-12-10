#!/usr/bin/env python3
"""M 96 minus M 64 per D, exact in hi+lo. usage: changes.py <delta_dd_lowD.csv> <out dir>"""
import csv, json, sys
from fractions import Fraction as F
rows = {r["D"]: r for r in csv.DictReader(open(sys.argv[1])) if r["M"] == "64"}
import glob
print("| D | Delta M 96 | |F| | M96 - M64 |\n|---|---|---|---|")
for D in [l.split()[0] for l in open(sys.argv[2] + "/../inputs/list_full.txt")]:
    try:
        r = [json.loads(x) for x in open(f"{sys.argv[2]}/lift_D{D}.jsonl") if x.strip()][-1]
    except OSError:
        continue
    c = rows[D]
    d = (F(float(r["Delta"])) + F(float(r["Delta_lo"]))) - (F(float(c["Delta_hi"])) + F(float(c["Delta_lo"])))
    print(f"| {D} | {r['Delta']!r} | {r['F']:.2e} | {float(d):.4e} |")
