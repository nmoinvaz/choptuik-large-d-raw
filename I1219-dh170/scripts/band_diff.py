#!/usr/bin/env python3
"""#1219: |value - band Delta| per row of a band_eval.py output, in arb at 256 bits, in units of the row's E and of 1e-30.
    python3 -I band_diff.py BAND.csv EVAL.json [--bar=1e-30]       exit 1 if a row misses the bar
"""
import csv
import json
import sys

from flint import arb, ctx

ctx.prec = 256
bar = float(next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--bar=")), "1e-30"))
pos = [a for a in sys.argv[1:] if not a.startswith("--")]
band = {r["D"]: r for r in csv.DictReader(open(pos[0]))}
ev = json.load(open(pos[1]))
bad, rows = 0, []
for r in ev["rows"]:
    b = band[r["D_str"]]
    d = arb(r["Delta"]) - arb(b["Delta"])
    dv = float(d.mid())
    E = float(b["E"])
    rows.append((r["D_str"], b["use"], dv, dv / E))
    bad += abs(dv) > bar
print(f"mode {ev['mode']}: {len(rows)} rows, {bad} with |value - band| > {bar:g}")
for D, use, dv, q in rows[:int(next((a.split('=', 1)[1] for a in sys.argv[1:] if a.startswith('--show=')), 12))]:
    print(f"  D {D:>22s} {use:5s} value - band {dv:+.3e}  = {q:+.3e} E")
sys.exit(1 if bad else 0)
