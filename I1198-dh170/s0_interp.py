#!/usr/bin/env python3
"""Step 0 of PLAN.md (#1198): the dd rows' offset from the qd kf 21 row at D 67.742203, from stored rows only.

    python3 s0_interp.py HP_DATA_DIR [--mutate=plant]

HP_DATA_DIR holds delta_dd.csv and delta_kf21.csv (hp/data of a checkout). Exit 1 when a control or the bar fails.
Controls as written in PLAN.md section 3: leave-one-out of the rows of D 67.70-67.767 (a choice enters the spread only if its
largest miss is <= 3e-16), and a planted +3e-15 on every row above D 67.0, which must raise e_A by 3e-15 +- 3e-16.
--mutate=plant: the planted shift is left out of the fit input, so the control must fire.
"""
import csv
import os
import sys

import mpmath as mp

mp.mp.dps = 50
D0 = mp.mpf("67.742203")
NS, WS = (3, 4, 5, 6), (mp.mpf("0.04"), mp.mpf("0.08"), mp.mpf("0.16"))
LOO_BAR, PLANT, PLANT_TOL, BAR = mp.mpf("3e-16"), mp.mpf("3e-15"), mp.mpf("3e-16"), mp.mpf("3e-15")
mutate = [a for a in sys.argv[1:] if a.startswith("--mutate")]
data = [a for a in sys.argv[1:] if not a.startswith("--")][0]

rows = [(mp.mpf(r["D"]), mp.mpf(r["Delta_hi"]) + mp.mpf(r["Delta_lo"])) for r in csv.DictReader(open(os.path.join(data, "delta_dd.csv")))
        if r["run"] == "T48-up70"]
q = [r for r in csv.DictReader(open(os.path.join(data, "delta_kf21.csv"))) if abs(float(r["D"]) - 67.742203) < 1e-9]
assert len(q) == 1
qd = sum((mp.mpf(q[0]["Delta_q%d" % i]) for i in range(4)), mp.mpf(0))


def fit_at(pts, x0, n, W):
    """value at x0 of the degree-n least-squares polynomial through pts within W of D0 (scaled variable)"""
    sel = [(d, v) for d, v in pts if abs(d - D0) <= W]
    if len(sel) < n + 2:
        return None
    A = mp.matrix([[((d - D0) / W) ** k for k in range(n + 1)] for d, _ in sel])
    c = mp.qr_solve(A, mp.matrix([v for _, v in sel]))[0]
    return sum(c[k] * ((x0 - D0) / W) ** k for k in range(n + 1))


def estimates(pts):
    return {(n, W): fit_at(pts, D0, n, W) for n in NS for W in WS}


def loo_miss(pts, n, W):
    worst = mp.mpf(0)
    for d, v in pts:
        if not (mp.mpf("67.70") <= d <= mp.mpf("67.767")):
            continue
        rest = [p for p in pts if p[0] != d]
        # the window is centred on D0, so the left-out row must lie inside it
        if abs(d - D0) > W:
            continue
        p = fit_at(rest, d, n, W)
        if p is None:
            return None
        worst = max(worst, abs(p - v))
    return worst


def run(pts, label):
    est = estimates(pts)
    ok = {}
    for k, v in est.items():
        m = loo_miss(pts, *k)
        ok[k] = (v, m, v is not None and m is not None and m <= LOO_BAR)
    good = [v for v, m, g in ok.values() if g]
    print(f"[{label}] choices passing the leave-one-out: {len(good)} of {len(ok)}")
    for k, (v, m, g) in sorted(ok.items(), key=lambda kv: (kv[0][1], kv[0][0])):
        print(f"   n {k[0]} W {mp.nstr(k[1], 2)}: e_A {mp.nstr(v - qd, 6) if v is not None else None}  LOO miss {mp.nstr(m, 3) if m is not None else None}  {'in' if g else 'out'}")
    if not good:
        return None
    mid = (max(good) + min(good)) / 2
    return mid - qd, (max(good) - min(good)) / 2


pts = rows
base = run(pts, "rows as stored")
bad = 0
if base is None:
    print("no choice passes the leave-one-out control")
    sys.exit(1)
eA, spread = base
print(f"e_A = {mp.nstr(eA, 6)}  spread over the passing choices (half range) {mp.nstr(spread, 3)}  [spread over fit choices, not an enclosure]")
planted = [(d, v + (PLANT if d > 67 and "plant" not in "".join(mutate) else 0)) for d, v in rows]
pl = run(planted, "planted +3e-15 above D 67.0")
rise = pl[0] - eA if pl else None
print(f"planted rise {mp.nstr(rise, 6) if rise is not None else None} against {mp.nstr(PLANT, 2)} +- {mp.nstr(PLANT_TOL, 2)}")
if rise is None or abs(rise - PLANT) > PLANT_TOL:
    print("CONTROL FIRES: the planted shift is not recovered")
    bad = 1
if abs(eA) + spread > BAR:
    print(f"BAR FAILS: |e_A| + spread = {mp.nstr(abs(eA) + spread, 4)} > 3e-15")
    bad = 1
pred = mp.mpf("0.7e-15") <= eA <= mp.mpf("1.5e-15")
print(f"prediction e_A in [0.7e-15, 1.5e-15]: {'held' if pred else 'MISSED'}")
sys.exit(bad)
