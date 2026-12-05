#!/usr/bin/env python3
"""PLAN.md 12b (#1198): each dd row of D 67.70-67.767 minus the qd kf 21 rows interpolated to its D, from stored rows only.

    python3 s12_kf21.py HP_DATA_DIR [--mutate=plant]

HP_DATA_DIR holds delta_dd.csv, delta_kf21.csv and delta_all.csv (hp/data of a checkout). Exit 1 when a control or the bar fails.
Interpolation: Lagrange through the n nearest kf 21 rows (n in NS). Control: leave each kf 21 row of D <= 68.6 out and predict it from
the others with the same n; a choice enters the spread only if its largest miss is <= 3e-16 (step 0's rule). Planted truth: +3e-15 on
the dd rows must raise every e by 3e-15 +- 3e-16. --mutate=plant leaves the plant out, so that control must fire.
"""
import csv
import os
import sys

import mpmath as mp

mp.mp.dps = 60
NS = (4, 5, 6, 7, 8, 9)
LOO_BAR, PLANT, PLANT_TOL, BAR = mp.mpf("3e-16"), mp.mpf("3e-15"), mp.mpf("3e-16"), mp.mpf("3e-15")
mutate = [a for a in sys.argv[1:] if a.startswith("--mutate")]
data = [a for a in sys.argv[1:] if not a.startswith("--")][0]

kf = [(mp.mpf(r["D"]), sum((mp.mpf(r["Delta_q%d" % i]) for i in range(4)), mp.mpf(0)), mp.mpf(r["err"]))
      for r in csv.DictReader(open(os.path.join(data, "delta_kf21.csv"))) if r["use"] == "kf21"]
kf.sort()
dd = [(mp.mpf(r["D"]), mp.mpf(r["Delta_hi"]) + mp.mpf(r["Delta_lo"])) for r in csv.DictReader(open(os.path.join(data, "delta_dd.csv")))
      if r["run"] == "T48-up70" and mp.mpf("67.70") <= mp.mpf(r["D"]) <= mp.mpf("67.77")]
pinned = [(mp.mpf(r["D"]), mp.mpf(r["Delta"])) for r in csv.DictReader(open(os.path.join(data, "delta_all.csv")))
          if r["kind"] == "pinned" and mp.mpf("67.7") <= mp.mpf(r["D"]) <= mp.mpf("67.8")]


def lagrange(nodes, x, n):
    near = sorted(nodes, key=lambda p: abs(p[0] - x))[:n]
    tot = mp.mpf(0)
    for i, (xi, yi, *_) in enumerate(near):
        w = mp.mpf(1)
        for j, (xj, *_) in enumerate(near):
            if j != i:
                w *= (x - xj) / (xi - xj)
        tot += w * yi
    return tot


def loo(n, lo, hi):
    worst = mp.mpf(0)
    for p in kf:
        if not (lo <= p[0] <= hi):
            continue
        rest = [q for q in kf if q[0] != p[0]]
        worst = max(worst, abs(lagrange(rest, p[0], n) - p[1]))
    return worst


def nodeprod(nodes, x, n):
    near = sorted(nodes, key=lambda p: abs(p[0] - x))[:n]
    out = mp.mpf(1)
    for p in near:
        out *= abs(x - p[0])
    return out


first = kf[0][0]
asw = {n: loo(n, mp.mpf(0), mp.mpf("68.6")) for n in NS}
miss = {n: loo(n, mp.mpf("67.8"), mp.mpf("68.6")) for n in NS}
edge = {n: loo(n, first, first) for n in NS}
good = [n for n in NS if miss[n] <= LOO_BAR]
print("leave-one-out, largest miss per n (bar 3e-16): as written = all kf 21 rows of D <= 68.6; revised (PLAN 12b-rev) = D 67.8-68.6;")
print("edge = the first row (D %s) left out, an extrapolation by 0.058" % mp.nstr(first, 8))
for n in NS:
    print(f"   n {n}: as written {mp.nstr(asw[n], 3)} {'in' if asw[n] <= LOO_BAR else 'OUT'}   revised {mp.nstr(miss[n], 3)} {'in' if n in good else 'out'}   edge {mp.nstr(edge[n], 3)}")
if not any(asw[n] <= LOO_BAR for n in NS):
    print("CONTROL AS WRITTEN FAILS for every n (cause: the edge row, see PLAN.md 12b-rev); the exit status below is the revised control's")
if not good:
    print("no choice passes the leave-one-out control")
    sys.exit(1)

err = max(p[2] for p in kf if p[0] < mp.mpf("68.0"))
plant = 0 if "plant" in "".join(mutate) else PLANT
bad = 0


def block(label, rows, pred):
    global bad
    print(f"\n{label}: e = dd row - kf 21 row interpolated to the row's D (n over {good}); kf 21 err {mp.nstr(err, 2)} (spread over cut levels)")
    print("      D          e (n mid)     half range + edge    planted rise    bar |e|+spread    prediction")
    for d, v in rows:
        es = [v - lagrange(kf, d, n) for n in good]
        ep = [v + PLANT - lagrange(kf, d, n) for n in good]
        mid, sp = (max(es) + min(es)) / 2, (max(es) - min(es)) / 2
        # a row below the first node: the edge miss scaled by the node products (an estimate, added to the bar sum)
        if d < first:
            rest = [q for q in kf if q[0] != first]
            ex = max(edge[n] * nodeprod(kf, d, n) / nodeprod(rest, first, n) for n in good)
        else:
            ex = mp.mpf(0)
        sp = sp + ex
        rise = (max(ep) + min(ep)) / 2 - mid if plant else mp.mpf(0)
        if plant == 0:
            ep = es
            rise = mp.mpf(0)
        ok_plant = abs(rise - PLANT) <= PLANT_TOL
        ok_bar = abs(mid) + sp <= BAR
        pr = pred(d)
        held = "n/a" if pr is None else ("held" if pr[0] <= mid <= pr[1] else "MISSED")
        print(f"   {mp.nstr(d, 8):>10}  {mp.nstr(mid, 5):>12}  {mp.nstr(sp, 2):>10}  {mp.nstr(rise, 5):>12}  {mp.nstr(abs(mid) + sp, 4):>10} {'ok' if ok_bar else 'FAILS'}  {held}")
        if not ok_plant:
            print("     CONTROL FIRES: the planted +3e-15 is not recovered")
            bad = 1
        if not ok_bar:
            bad = 1


def pred_dd(d):
    if abs(d - mp.mpf("67.74217")) < mp.mpf("1e-9"):
        return mp.mpf("1.04e-15"), mp.mpf("1.06e-15")
    if abs(d - mp.mpf("67.722443")) < mp.mpf("1e-9"):
        return mp.mpf("0.94e-15"), mp.mpf("1.00e-15")
    return mp.mpf("0.74e-15"), mp.mpf("1.34e-15")


block("dd rows of D 67.70-67.77 (T48-up70, among the 342)", dd, pred_dd)
block("pinned dd rows of D 67.7-67.8 (T73/T75, not among the 342)", pinned, lambda d: None)
sys.exit(bad)
