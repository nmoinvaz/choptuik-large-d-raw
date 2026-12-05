#!/usr/bin/env python3
"""#1219 T2: the band rows against the smooth formulas of #1206 (hp/data/formula_cut_refit_ns-18.2_{K32,K40_drop650,K48}.json on wip/i1206 8a74707d),
mpmath at 60 digits, the file's n_s_exact. For a band_eval.py output (the value Delta_L at D_eval) and the band file's stored Delta:
    r_stored = |Delta_band - formula(D_f)| / E,   r_new = |Delta_L(D_f) - formula(D_f)| / E,   D_f = float(D_str),  E the band file's.
    python3 -I formula_gap.py BAND.csv EVAL_FLOAT.json COEF1.json COEF2.json COEF3.json [--rows=D,D,..] [--bar=3]
Prints a table; exit 1 if a row of --rows has max over the coefficient files of r_new above the bar.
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
ev = {r["D_str"]: r for r in json.load(open(pos[1]))["rows"]}
files = [(os.path.basename(p).replace("formula_cut_refit_ns-18.2_", "").replace(".json", ""), json.load(open(p))) for p in pos[2:]]
rows = opt["rows"].split(",") if "rows" in opt else sorted(ev, key=float)
bar = float(opt.get("bar", 3))
print(f"{'D':>20s} {'E':>9s} " + " ".join(f"{n[:12]:>12s} stored/new" for n, _ in files) + "   (|gap| / E)")
worst = 0.0
for D in rows:
    b, e = band[D], ev[D]
    E = float(b["E"])
    out = []
    for n, j in files:
        c = [mp.mpf(v) for v in j["c"]]
        f = delta_at(c, mp.mpf(j["n_s_exact"]), mp.mpf(float(D)))
        out.append((abs(mp.mpf(b["Delta"]) - f) / E, abs(mp.mpf(e["Delta"]) - f) / E))
    if "rows" in opt:
        worst = max(worst, max(float(q[1]) for q in out))
    print(f"{D:>20s} {E:9.2e} " + " ".join(f"{float(s):12.4g} {float(n):<10.4g}" for s, n in out))
if "rows" in opt:
    print(f"max over the files of r_new on these rows {worst:.4g} (bar {bar:g}): {'PASS' if worst <= bar else 'FAIL'}")
    sys.exit(0 if worst <= bar else 1)
