#!/usr/bin/env python3
"""#1219 step 3 (reading), a diagnostic on #1206's fit input: the direct rows of delta_all.csv at the pinned commit against a #1206 formula, with D read as the
double float(D) (what formula_cut_refit.load_rows did) and as the exact decimal of the string. mpmath at 60 digits, sigma = max(err, 1e-25).
    python3 -I direct_rows_dec_vs_f.py COEF.json [--commit fae52d9b] [--Dmin 245] [--Dmax 1e9]
Prints per row r/sigma at D_f and at D_dec and (D_dec - D_f)/ulp, and per band of D the max |r|/sigma at each. Reported, not a rule.
"""
import csv
import json
import math
import os
import subprocess
import sys

import mpmath as mp

mp.mp.dps = 60
HP = os.path.expanduser("~/Source/choptuik-1206")
arg = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d  # noqa: E731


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
blob = subprocess.run(["git", "-C", HP, "show", f"{arg('--commit', 'fae52d9b')}:hp/data/delta_all.csv"], check=True, capture_output=True, text=True).stdout
lo, hi = float(arg("--Dmin", 245)), float(arg("--Dmax", 1e9))
rows = [r for r in csv.DictReader(blob.splitlines()) if r["kind"] == "direct" and lo <= float(r["D"]) <= hi and float(r["D"]) != 1414.0]
print(f"{os.path.basename(sys.argv[1])}: {len(rows)} direct rows, D {lo:g}..{hi:g}")
print(f"{'D':>20s} {'sigma':>9s} {'(Ddec-Df)/ulp':>14s} {'r/sigma at D_f':>15s} {'at D_dec':>10s}")
bands = {}
for r in sorted(rows, key=lambda r: float(r["D"])):
    f = float(r["D"])
    sg = max(float(r["err"]), 1e-25)
    dl = mp.mpf(r["Delta"])
    ulp = float((mp.mpf(r["D"]) - mp.mpf(f)) / mp.mpf(math.ulp(f)))
    rf = float((delta_at(c, ns, mp.mpf(f)) - dl) / sg)
    rd = float((delta_at(c, ns, mp.mpf(r["D"])) - dl) / sg)
    print(f"{r['D']:>20s} {sg:9.2e} {ulp:+14.3f} {rf:15.3g} {rd:10.3g}")
    b = bands.setdefault(10 ** int(math.log10(f)), [0, 0, 0])
    b[0] += 1
    b[1] = max(b[1], abs(rf))
    b[2] = max(b[2], abs(rd))
print("per decade of D: rows, max |r|/sigma at D_f, at D_dec")
for k in sorted(bands):
    print(f"  {k:>6d}-: {bands[k][0]:3d} {bands[k][1]:12.4g} {bands[k][2]:12.4g}")
