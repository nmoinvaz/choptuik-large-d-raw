#!/usr/bin/env python3
"""#1153 probe 3: the predictions of the continued family at the pilot's D and at #1152's D, from the Delta(D) series.

    python3 p3_series_pilot.py DELTA_ALL_CSV SERIES_DIR OUT_DIR [--mutate]

The series and the sum are those of raw I1152-mac/probes/p1_bland_vs_ours.py (copied below): Delta(D0 + h) =
sum_k Delta_k h^k at D0 3.0475 (raw I1067-dh610 M 512, I1014-dh170 M 384p and M 320; anm_lowd.py --save_series),
k <= 8 for M 512 and k <= 7 for the others; the bar is the geometric-tail estimate of the last term, not a bound. Here
also dDelta/dD = sum_k k Delta_k h^(k-1) at the same orders. D: 3.04315 (the control: the sum must equal Newton's
Delta of hp/data/delta_all.csv to 1e-9), 3.0430 and 3.0425 (the pilot below the closing at 3.04312), 3.03 and 3.02
(#1152's targets). Writes pilot_predictions.csv. --mutate scales Delta_3 by 1.001; the control must then fail.
Exit 0 if the control passes.
"""
import csv
import os
import sys

import numpy as np

dcsv, sdir, out = sys.argv[1:4]
mutate = "--mutate" in sys.argv
delta = {}
for r in csv.DictReader(line for line in open(dcsv) if not line.startswith("#")):
    delta[round(float(r["D"]), 6)] = float(r["Delta"])


def series(name):
    z = np.load(os.path.join(sdir, name), allow_pickle=False)
    c = np.array(z["delta_hi"], dtype=float) + np.array(z["delta_lo"], dtype=float)
    if mutate:
        c[3] *= 1.001
    return float(z["D0"]), int(z["M"]), c


def tsum(c, h, kmax):
    terms = [c[k] * h ** k for k in range(kmax + 1)]
    r = abs(terms[-1] / terms[-2])
    return sum(terms), abs(terms[-1]) * r / (1 - r) if r < 1 else float("inf"), terms


def dsum(c, h, kmax):
    terms = [k * c[k] * h ** (k - 1) for k in range(1, kmax + 1)]
    r = abs(terms[-1] / terms[-2])
    return sum(terms), abs(terms[-1]) * r / (1 - r) if r < 1 else float("inf")


ok = True
rows = []
for name, kmax in (("series_D3.0475_M512_N12.npz", 8), ("series_D3.0475_M384p_N12.npz", 7),
                   ("series_D3.0475_M320_N12.npz", 7)):
    D0, M, c = series(name)
    for D in (3.04315, 3.0430, 3.0425, 3.03, 3.02):
        s, tail, terms = tsum(c, D - D0, kmax)
        d, dtail = dsum(c, D - D0, kmax)
        nw = delta.get(round(D, 6))
        rows.append(dict(series=name.split("_")[2], M=M, kmax=kmax, D=D, h=f"{D - D0:+.5f}", Delta=f"{s:.12f}",
                         tail_est=f"{tail:.2e}", dDelta_dD=f"{d:.8f}", dtail_est=f"{dtail:.2e}",
                         newton_Delta="" if nw is None else f"{nw:.12f}",
                         sum_minus_newton="" if nw is None else f"{s - nw:+.2e}"))
        if M == 512 and nw is not None:
            good = abs(s - nw) < 1e-9
            ok &= good
            print(f"control at D {D}: |sum - Newton| = {abs(s - nw):.2e} {'< 1e-9 PASS' if good else '>= 1e-9 FAIL'}")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "pilot_predictions.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
for r in rows:
    print(r)
print("PASS" if ok else "FAIL", "(mutated Delta_3)" if mutate else "")
sys.exit(0 if ok else 1)
