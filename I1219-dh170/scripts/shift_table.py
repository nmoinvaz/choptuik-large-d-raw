#!/usr/bin/env python3
"""#1219: per row of the band file, how far the decimal D_s is from the double float(D_s), and how far the value at the double is from the stored one.
    python3 -I shift_table.py BAND.csv EVAL_FLOAT.json [--out=CSV] [--show=N]
Columns: D, use, E, (D_dec - D_f)/ulp, Delta_L(D_f) - Delta_band, that in E.  Summary by use.
"""
import csv
import json
import math
import sys

import mpmath as mp
from flint import arb, ctx

ctx.prec = 256
mp.mp.dps = 60
opt = dict(a.lstrip("-").split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
pos = [a for a in sys.argv[1:] if not a.startswith("--")]
band = list(csv.DictReader(open(pos[0])))
ev = {r["D_str"]: r for r in json.load(open(pos[1]))["rows"]}
rows = []
for b in band:
    f = float(b["D"])
    dd = float((mp.mpf(b["D"]) - mp.mpf(f)) / mp.mpf(math.ulp(f)))
    d = float((arb(ev[b["D"]]["Delta"]) - arb(b["Delta"])).mid())
    rows.append(dict(D=b["D"], use=b["use"], E=float(b["E"]), dD_ulp=dd, shift=d, shift_E=d / float(b["E"])))
if "out" in opt:
    with open(opt["out"], "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
for u in ("row", "check", "open"):
    s = [r for r in rows if r["use"] == u]
    if not s:
        continue
    q = sorted(abs(r["shift_E"]) for r in s)
    n0 = sum(abs(r["shift"]) <= 1e-30 for r in s)
    print(f"use {u:5s}: {len(s):3d} rows, {n0:3d} with the decimal equal to the double (shift <= 1e-30), |shift|/E median {q[len(q) // 2]:.3g}, max {q[-1]:.3g}, "
          f"{sum(x > 1 for x in q)} above 1 E, {sum(x > 3 for x in q)} above 3 E")
big = sorted(rows, key=lambda r: -abs(r["shift_E"]))[:int(opt.get("show", 8))]
print("largest |shift|/E:")
for r in big:
    print(f"  D {r['D']:>20s} {r['use']:5s} E {r['E']:.2e}  (D_dec - D_f)/ulp {r['dD_ulp']:+.3f}  shift {r['shift']:+.3e} = {r['shift_E']:+.3g} E")
print("the three rows:")
for r in rows:
    if r["D"] in ("400.0", "2828.4271247461903", "5656.854249492381"):
        print(f"  D {r['D']:>20s} {r['use']:5s} E {r['E']:.2e}  (D_dec - D_f)/ulp {r['dD_ulp']:+.3f}  shift {r['shift']:+.3e} = {r['shift_E']:+.3g} E")
