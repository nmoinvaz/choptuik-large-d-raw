#!/usr/bin/env python3
"""#1156 stage 1b: how g converges with dx, and the late-time rate of the central signal, per run.

    python3 convergence_1b.py STAGE1B_RUNS OUT_DIR

Writes OUT_DIR/convergence_1b.csv: per arithmetic and D with dx 4e-4, 2e-4, 1e-4, the differences d1 = g(2e-4) -
g(4e-4) and d2 = g(1e-4) - g(2e-4), their ratio, the observed order log2(d1/d2) (2 for a second-order scheme in its
asymptotic range) and the Richardson value g(1e-4) + d2 / (2^p - 1) at that order (an estimate). And
OUT_DIR/late_1b.csv: per run, max |d chi(0)/dt| / A for t < 4.5 and t >= 4.5 and the fitted exponential rate of
|d chi(0)/dt| on t >= 4.5, from the central history stored every 10th step (a growing mode shows as a positive rate).
"""
import csv
import glob
import json
import math
import os
import sys

import numpy as np

runs, out = sys.argv[1:3]
os.makedirs(out, exist_ok=True)
rec = {os.path.basename(p)[:-5]: json.load(open(p)) for p in glob.glob(os.path.join(runs, "*.json"))}
rows = []
for ar in ("dd", "f64"):
    for D in ("D30", "D40", "D60"):
        g = [rec.get(f"{ar}_{D}_dx{dx}", {}).get("g") for dx in ("4e-4", "2e-4", "1e-4")]
        if None in g:
            continue
        d1, d2 = g[1] - g[0], g[2] - g[1]
        q = d1 / d2 if d2 else float("nan")
        p = math.log2(q) if q > 0 else float("nan")
        rich = g[2] + d2 / (2 ** p - 1) if p == p and p > 0 else float("nan")
        rows.append(dict(arithmetic=ar, D=D, g_dx4e_4=f"{g[0]:.6e}", g_dx2e_4=f"{g[1]:.6e}", g_dx1e_4=f"{g[2]:.6e}",
                         d1=f"{d1:.4e}", d2=f"{d2:.4e}", d1_over_d2=f"{q:.4f}", order=f"{p:.3f}",
                         richardson_estimate=f"{rich:.6e}"))
with open(os.path.join(out, "convergence_1b.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
late = []
for name in sorted(rec):
    p = os.path.join(runs, name + "_central.npy")
    if not os.path.exists(p) or name.startswith("main"):
        continue
    c = np.load(p)
    t, x = c[:, 0], c[:, 1]
    d = np.abs(np.diff(x) / np.diff(t))
    tm = t[:-1]
    m = (tm >= 4.5) & (d > 0) & np.isfinite(d)
    rate = float(np.polyfit(tm[m], np.log(d[m]), 1)[0]) if m.sum() > 10 else float("nan")
    late.append(dict(run=name, max_t_lt_4p5=f"{d[tm < 4.5].max():.4e}", max_t_ge_4p5=f"{d[tm >= 4.5].max():.4e}",
                     late_rate=f"{rate:.3f}"))
with open(os.path.join(out, "late_1b.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(late[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(late)
for r in rows + late:
    print(r)
