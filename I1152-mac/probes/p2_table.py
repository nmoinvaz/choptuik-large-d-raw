#!/usr/bin/env python3
"""#1152 probe 2's controls as a table: every triple of central extrema, its Delta, and the true Delta.

    python3 p2_table.py OUT_CSV REPO PREFIX [PREFIX ...]     # e.g. p2_D4 p2_D3.05

Reads <prefix>_central_sub.npy (t, chi(0), max mu) and <prefix>_result.json written by p2_evolve_l0.py, recomputes the
extrema with the same rule (sign changes of the differences of chi(0)), and writes one row per triple. T* is estimated
from triple k as t_{k+1} + (t_{k+1} - t_k) rho / (1 - rho), rho the triple's ratio: an estimate, used only to say at
what scale T* - t each triple ends. The true Delta is hp/data/delta_all.csv's at the same D.
Rule fixed after these two controls and before any run below D*: the estimate of a run is the mean of triples 2 and 3
(triple 1 contains the first implosion from the initial data; from triple 4 on, the triple's last extremum lies within
about 2 of the centre's grid steps, dx = 4e-4, of T*).
"""
import csv
import json
import os
import sys

import numpy as np

out, repo, prefixes = sys.argv[1], sys.argv[2], sys.argv[3:]
DX = 4e-4
true = {}
for r in csv.DictReader(line for line in open(os.path.join(repo, "hp/data/delta_all.csv")) if not line.startswith("#")):
    true[round(float(r["D"]), 6)] = float(r["Delta"])

rows = []
for p in prefixes:
    res = json.load(open(p + "_result.json"))
    D = round(res["D"], 6)
    c = np.load(p + "_central_sub.npy")
    t, chi = c[:, 0], c[:, 1]
    d = np.diff(chi)
    idx = np.where(np.sign(d[1:]) != np.sign(d[:-1]))[0] + 1
    tk = t[idx]
    trip = []
    for k in range(1, len(tk) - 1):
        a, b = tk[k] - tk[k - 1], tk[k + 1] - tk[k]
        rho = b / a
        if not 0 < rho < 1:
            continue
        Ts = tk[k + 1] + b * rho / (1 - rho)
        trip.append((k, tk[k - 1], tk[k], tk[k + 1], -2 * np.log(rho), Ts))
    for j, (k, t0, t1, t2, De, Ts) in enumerate(trip, start=1):
        rows.append(dict(D=D, triple=j, t_a=f"{t0:.6f}", t_b=f"{t1:.6f}", t_c=f"{t2:.6f}", Delta_est=f"{De:.4f}",
                         Delta_true=f"{true[D]:.6f}", err=f"{De - true[D]:+.4f}", Tstar_est=f"{Ts:.6f}",
                         Tstar_minus_tc_over_dx=f"{(Ts - t2) / DX:.1f}", in_rule=int(j in (2, 3)),
                         A_lo=repr(res["A_lo"]), rel_bracket=f"{res['rel']:.2e}"))
    sel = [float(r["Delta_est"]) for r in rows if r["D"] == D and r["in_rule"]]
    m = float(np.mean(sel))
    print(f"D {D}: triples 2-3 {sel}, mean {m:.4f}, true {true[D]:.6f}, error {m - true[D]:+.4f}")
with open(out, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
