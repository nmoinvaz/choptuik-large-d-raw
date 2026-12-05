#!/usr/bin/env python3
"""#1221: controls and cross-checks (REPORT.md 0.3, 0.4) and the spread over data subsets.

    nice -n 10 ~/venv/bin/python -I controls.py WORKTREE PLANTED.json OUT.json
1. mutate: the real table with the row D 245.64's T moved by +5%: its LOO must give z_u > 1 (rule 0.4).
2. sign:   planted P2, one row's sign flipped (D 245.64), seeds 1-40: that row's LOO must exceed the planted bar (rule 0.3b).
3. tight sweep (post hoc, not registered): the divisor of the bar at which planted coverage first falls below 90%, per target.
4. subsets: prediction at the three targets from the rows with D >= Dc, Dc in the matrix's list (spread over data subsets).
5. exact-rational Lagrange interpolation through the lowest m rows in 1/(D-2) (a second implementation: no least squares, no
   candidate rule, no mpmath; shares only the stored rows).
"""
import json
import os
import sys
from decimal import Decimal
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mpmath as mp  # noqa: E402
import numpy as np  # noqa: E402
import tailfit as tf  # noqa: E402

WT, PL, OUT = sys.argv[1:4]
U = tf.U
rows = tf.load_rows()
n = len(rows)
pl = json.load(open(PL))
cal = pl["err_sum"]["cal"]
rec = pl["err_sum"]["rec"]
out = {}


def Fof(name):
    return max(cal[f"{t}|{name}"]["F"] for t in ("P1", "P2", "P3"))


i245 = next(i for i, r in enumerate(rows) if r["D_str"] == "245.6366177558899")
sig = [mp.mpf(r["err_sum"]) / U for r in rows]
sc_loo = {s[0]: s for s in tf.scenarios(rows) if s[1] == "loo"}
scn = sc_loo[f"loo {rows[i245]['D_str']}"]

# 1. mutate
y0 = [r["T"] for r in rows]
y1 = list(y0)
y1[i245] = y0[i245] * mp.mpf("1.05")
p0 = tf.run_scn(rows, scn, y0, sig)
p1 = tf.run_scn(rows, scn, y1, sig)
F = Fof(scn[0])
bar0 = float(max(p0["h"], p0["s"]) * U) * F
bar1 = float(max(p1["h"], p1["s"]) * U) * F
m0 = abs(float((p0["value"] - y0[i245]) * U))
m1 = abs(float((p1["value"] - y1[i245]) * U))
out["mutate"] = dict(row=rows[i245]["D_str"], shift=float((y1[i245] - y0[i245]) * U), unmutated=dict(miss=m0, bar=bar0, z_u=m0 / bar0),
                     mutated=dict(miss=m1, bar=bar1, z_u=m1 / bar1), fires=bool(m1 / bar1 > 1 and m0 / bar0 <= 1))

# 2. sign (planted P2)
f = tf.truths()["P2"]
truth_row = [f(r["D"]) for r in rows]
z_list = []
for sd in range(1, 41):
    rng = np.random.default_rng(sd)
    z = rng.standard_normal(n)
    y = [truth_row[i] + sig[i] * mp.mpf(float(z[i])) for i in range(n)]
    y[i245] = -y[i245]
    p = tf.run_scn(rows, scn, y, sig)
    miss = abs(float((p["value"] - y[i245]) * U))
    bar = float(max(p["h"], p["s"]) * U) * cal[f"P2|{scn[0]}"]["F"]
    z_list.append(miss / bar)
out["sign"] = dict(row=rows[i245]["D_str"], z_min=min(z_list), z_median=float(np.median(z_list)), n_fire=sum(z > 1 for z in z_list),
                   fires=bool(min(z_list) > 1))

# 3. tight sweep
sweep = {}
for t in tf.TARGETS:
    row = {}
    for div in (1, 10, 30, 100, 300, 1000):
        covs = []
        for tn in ("P1", "P2", "P3"):
            r = rec[f"{tn}|target {t}"]
            e = np.abs(np.array(r["err"]))
            bar = np.maximum(np.array(r["h"]), np.array(r["s"]))
            Fc = cal[f"{tn}|target {t}"]["F"]
            covs.append(float((e[20:] <= Fc * bar[20:] / div).mean()))
        row[str(div)] = covs
    sweep[t] = row
out["tight_sweep"] = sweep

# 4. subsets
sub = {}
for dc in ["196"] + tf.CELL_DC:
    dcm = tf.mpd(dc)
    fit = tuple(i for i in range(n) if rows[i]["D"] >= dcm - mp.mpf("1e-30"))
    d = {}
    for t in tf.TARGETS:
        p = tf.predict([rows[i]["D"] for i in fit], [y0[i] for i in fit], [sig[i] for i in fit], tf.mpd(t))
        d[t] = dict(pred=float(p["value"] * U), h=float(p["h"] * U), s=float(p["s"] * U), lo=float(p["lo"] * U), hi=float(p["hi"] * U),
                    central=list(p["central"]), n_fit=len(fit))
    sub[dc] = d
out["subsets"] = sub


# 5. exact-rational Lagrange in 1/(D-2) through the lowest m rows
def lagrange(xs, ys, x):
    tot = Fraction(0)
    for i in range(len(xs)):
        li = Fraction(1)
        for j in range(len(xs)):
            if j != i:
                li *= (x - xs[j]) / (xs[i] - xs[j])
        tot += ys[i] * li
    return tot


import csv  # noqa: E402

raw = list(csv.DictReader(open(os.path.join(HERE, "tail_rows.csv"))))
raw.sort(key=lambda r: Fraction(Decimal(r["D_str"])))
Dx = [Fraction(Decimal(r["D_str"])) for r in raw]
Tx = [Fraction(Decimal(r["T_exact"])) for r in raw]
lag = {}
for c in (0, 2):
    for m in (3, 4, 5, 6, 7):
        xs = [1 / (d - c) for d in Dx[:m]]
        ys = Tx[:m]
        lag[f"c{c} m{m}"] = {t: float(lagrange(xs, ys, 1 / (Fraction(Decimal(t)) - c))) for t in tf.TARGETS}
out["lagrange"] = lag
json.dump(out, open(OUT, "w"), indent=1)
print(json.dumps(out["mutate"]))
print(json.dumps(out["sign"]))
for t in tf.TARGETS:
    print("tight sweep", t, sweep[t])
for dc, d in sub.items():
    print("Dc", dc, {t: f"{d[t]['pred']:+.5e} (h {d[t]['h']:.1e})" for t in d})
for k, v in lag.items():
    print("lagrange", k, {t: f"{x:+.5e}" for t, x in v.items()})
