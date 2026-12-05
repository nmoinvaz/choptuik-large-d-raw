#!/usr/bin/env python3
"""#1206 diagnostic: the ladder_fit rows at D 2828.43 and 5656.85 against a coefficient file, as the shift in D that would remove the gap.

For each ladder_fit row of delta_all.csv at the pinned commit with D >= 1000, prints formula - Delta with D read as the decimal of its string and
as the double (the first run's reader), the formula's slope dDelta/dD there, the implied shift (formula - Delta) / slope of the double reading,
and that shift over one unit in the last place of the double D. Reported, not a rule.
    python3 ladder_row_shift.py COEF.json [--commit fae52d9b]
"""
import csv
import json
import math
import os
import subprocess
import sys

import mpmath as mp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))     # -I drops the script's directory
import eval_check as EC  # noqa: E402

mp.mp.dps = 60
j = json.load(open(sys.argv[1]))
commit = sys.argv[sys.argv.index("--commit") + 1] if "--commit" in sys.argv else "fae52d9b"
blob = subprocess.run(["git", "-C", EC.HP, "show", f"{commit}:hp/data/delta_all.csv"], check=True, capture_output=True, text=True).stdout
c, ns = [mp.mpf(v) for v in j["c"]], mp.mpf(j["n_s_exact"])
print(f"{os.path.basename(sys.argv[1])}: ladder_fit rows at D >= 1000")
print("        D      formula-Delta at decimal   at double        slope       implied D shift (double)    shift / ulp(D)")
for r in csv.DictReader(blob.splitlines()):
    D = float(r["D"])
    if r["kind"] == "ladder_fit" and D >= 1000:
        dd = EC.delta_at(c, ns, r["D"]) - mp.mpf(r["Delta"])
        d = EC.delta_at(c, ns, mp.mpf(D)) - mp.mpf(r["Delta"])
        h = mp.mpf("1e-3")
        slope = (EC.delta_at(c, ns, mp.mpf(D) + h) - EC.delta_at(c, ns, mp.mpf(D) - h)) / (2 * h)
        print(f"{D:12.6f} {mp.nstr(dd, 4):>20s} {mp.nstr(d, 4):>14s} {mp.nstr(slope, 4):>14s} {mp.nstr(d / slope, 4):>16s} {mp.nstr(d / slope / math.ulp(D), 4):>14s}")
