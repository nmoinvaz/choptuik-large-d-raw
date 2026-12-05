#!/usr/bin/env python3
"""#1198: e(D) = c13 - shift13 at the nodes from the chain records of this folder, and P1-P3 of PLAN.md section 5.

    cd ~/Source/choptuik-1198/hp && ~/Source/choptuik-1169-bump-venv/bin/python RAW/I1198-dh170/e_nodes.py RAW [--mutate=p3]

e is an exact difference of converged polishes (B0): Delta(stored row) - Delta(no-cut solution of the same layout). A node is read only
when its four records (kf 13, 17, 21, none) pass B0; a missing record stops. --mutate=p3 moves e at the middle node by 5e-16, which P3
must refuse (exit 1). Prints the --plant_e node spec of hp/review/rv2_planted.py.
"""
import csv
import os
import sys

import mpmath as mp

sys.path.insert(0, os.getcwd())
import freezing_cut_dd as F   # noqa: E402

RAW = sys.argv[1]
MUT = "--mutate=p3" in sys.argv
F.FOLDER = "I1198-dh170"
NODES = {"D62": ("A", 1.166e-15, 0.99e-15, 1.34e-15), "D65": ("B", 1.101e-15, 0.94e-15, 1.27e-15),
         "D67": ("C", 1.0425e-15, 0.89e-15, 1.20e-15)}
BAR_E, BAR_SHIFT, BAR_LINE, BAR_KF15, BAR_STEP0 = 3e-15, 3e-16, 3e-16, 5e-16, 2e-16
KF15_B = 1.215e-15      # I1192-dh170-independent record at D 65.011736: Delta(kf 15 polish) - Delta(stored row) = -1.215e-15 (|F| 1.6e-19, est +2.0e-16)
E_STEP0 = 1.0378e-15    # PLAN.md section 7: stored rows against the qd kf 21 row at D 67.742203

pts, bad = [], 0
for tag, (name, c_pred, lo, hi) in NODES.items():
    try:
        r13, r17, r21, rn = (F.record(RAW, f"k{k}_{tag}") for k in (13, 17, 21, "n"))
    except SystemExit as ex:
        if name != "C":
            print(f"node {name} ({tag}): {ex}")
            bad += 1
            continue
        # node C has no chain (PLAN.md section 7): c13 of #1176 on the pin family (delta_kf21.csv) less the pilot's kf 13 shift
        c13 = next(float(q["c13"]) for q in csv.DictReader(open(os.path.join(os.getcwd(), "data", "delta_kf21.csv"))) if q["D"] == "67.742203")
        sh = float(F.shift(F.record(RAW, "k13_D67")))
        e = c13 - sh
        print(f"node C (D67) pilot only: c13 {c13:+.4e} (#1176, pin family)  shift13 {sh:+.2e}  e {e:+.4e}  c13 in band {lo <= c13 <= hi}  P1 {abs(e) <= BAR_E}")
        bad += abs(e) > BAR_E
        pts.append((67.74217, e, name))
        print(f"  step 0 (stored rows against the qd kf 21 row): pilot e - {E_STEP0:.4e} = {e - E_STEP0:+.2e}, bar {BAR_STEP0:.0e}: {abs(e - E_STEP0) <= BAR_STEP0}")
        continue
    dn = F.total(rn["Delta_q"])
    c = [float(F.total(r["Delta_q"]) - dn) for r in (r13, r17, r21)]
    sh = float(F.shift(r13))
    e = c[0] - sh + (5e-16 if MUT and name == "B" else 0.0)
    ok2 = abs(c[0]) > abs(c[1]) > abs(c[2]) and abs(c[2]) <= 1e-22
    print(f"node {name} D {r13['D']}: c13 {c[0]:+.4e} c17 {c[1]:+.2e} c21 {c[2]:+.2e}  shift13 {sh:+.2e}  e {e:+.4e}  "
          f"P2 c13 in [{lo:.2e}, {hi:.2e}] {lo <= c[0] <= hi}  |shift13| <= {BAR_SHIFT:.0e} {abs(sh) <= BAR_SHIFT}  B2 {ok2}  P1 {abs(e) <= BAR_E}")
    bad += abs(e) > BAR_E
    pts.append((float(r13["D"]), e, name))
    if name == "B":
        print(f"  independent (kf 15 record, e_B = 1.215e-15 + c15, c15 unmeasured and small): e - 1.215e-15 = {e - KF15_B:+.2e}, bar {BAR_KF15:.0e}: {abs(e - KF15_B) <= BAR_KF15}")
    if name == "C":
        print(f"  step 0 (stored rows against the qd kf 21 row): chain e - {E_STEP0:.4e} = {e - E_STEP0:+.2e}, bar {BAR_STEP0:.0e}: {abs(e - E_STEP0) <= BAR_STEP0}")

row = next(r for r in F.load() if r["D"].startswith("60.30"))
e60 = float(row["c13"]) - float(row["shift13"])
print(f"node D60 D {row['D']} (I1192-dh170, freezing_cut_dd.csv): c13 {float(row['c13']):+.4e}  shift13 {float(row['shift13']):+.2e}  e {e60:+.4e}")
allp = sorted([(float(row["D"]), e60, "D60")] + pts)
if len(allp) >= 3:
    xs, ys = [p[0] for p in allp], [p[1] for p in allp]
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    res = [y - (my + slope * (x - mx)) for x, y in zip(xs, ys)]
    print(f"P3 line through {n} nodes: slope {slope:+.3e} per D; residuals " + ", ".join(f"{p[2]} {r:+.1e}" for p, r in zip(allp, res))
          + f"; max {max(abs(r) for r in res):.1e}, bar {BAR_LINE:.0e}: {max(abs(r) for r in res) <= BAR_LINE}")
    bad += max(abs(r) for r in res) > BAR_LINE
print("--plant_e=nodes:" + ",".join(f"{x!r}={y:.6e}" for x, y, _ in allp))
sys.exit(1 if bad else 0)
