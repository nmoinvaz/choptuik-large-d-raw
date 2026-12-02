#!/usr/bin/env python3
"""#1152 stage 1b, phase 1: every valid triple of the four runs, where rule R stopped, and the must-fail control.

    python3 phase1_table.py RUN_DIR OUT_DIR

Reads s1b_D*_dx0.0002_w0.75_central_sub.npy and _result.json; writes stage1b_phase1_triples.csv (each valid triple in
time order: its Delta, rho, t_c, T* - t_c and that over dx, and rule R's action on it) and stage1b_phase1.csv (per run:
valid triples, before the stop, the reading, its error against the tabulated Delta, and the 3.05 band applied to the
3.1 run). Rule R is s1b_verdict.py's (imported), so the table is the verdict's own reading.
"""
import csv
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s1b_verdict as V  # noqa: E402

run_dir, out = sys.argv[1:3]
TRUE = {3.05: 2.484927163788103, 3.1: 2.773310704082209}  # hp/data/delta_all.csv, as in s1b_verdict.py's selftest
dx, w = 2e-4, 0.75
trows, prow, read = [], [], {}
for D in (3.02, 3.03, 3.05, 3.1):
    p = os.path.join(run_dir, V.name(D, dx, w))
    res = json.load(open(p + "_result.json"))
    c = np.load(p + "_central_sub.npy")
    t, chi = c[:, 0], c[:, 1]
    d = np.diff(chi)
    tk = t[np.where(np.sign(d[1:]) != np.sign(d[:-1]))[0] + 1]
    stopped, j = False, 0
    for k in range(1, len(tk) - 1):
        a, b = tk[k] - tk[k - 1], tk[k + 1] - tk[k]
        rho = b / a
        if not 0 < rho < 1:
            continue
        j += 1
        Ts = tk[k + 1] + b * rho / (1 - rho)
        gap = Ts - tk[k + 1]
        act = ("after the stop" if stopped else "STOP (T* - t_c < 5 dx)" if gap < V.RULE_LO * dx
               else "kept" if gap <= V.RULE_HI else "before the window")
        stopped |= gap < V.RULE_LO * dx
        trows.append(dict(D=D, triple=j, Delta=f"{-2 * np.log(rho):.4f}", rho=f"{rho:.4e}", t_c=f"{tk[k + 1]:.6f}",
                          Tstar_minus_tc=f"{gap:.4e}", over_dx=f"{gap / dx:.3f}", ruleR=act))
    kept, nvb = V.rule_r(t, chi, dx)
    assert kept == res["ruleR_kept"] and nvb == res["n_valid_before_stop"], p
    R = float(np.mean(kept)) if kept else float("nan")
    read[D] = R
    prow.append(dict(D=D, dx=dx, width=w, rel_bracket=f"{res['rel']:.2e}", n_extrema=res["n_extrema"],
                     n_valid=res["n_valid"], n_valid_before_stop=nvb, ruleR_kept=" ".join(f"{x:.4f}" for x in kept),
                     reading=f"{R:.4f}", Delta_table=f"{TRUE[D]:.6f}" if D in TRUE else "",
                     err=f"{R - TRUE[D]:+.4f}" if D in TRUE else "", band=V.BAND,
                     within_band=(int(abs(R - TRUE[D]) < V.BAND) if D in TRUE else "")))
mf = abs(read[3.1] - TRUE[3.05])
prow.append(dict(D="must-fail: 3.05 band on the 3.1 run", err=f"{mf:.4f}", band=V.BAND, within_band=int(mf < V.BAND)))
for fn, rows in (("stage1b_phase1_triples.csv", trows), ("stage1b_phase1.csv", prow)):
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with open(os.path.join(out, fn), "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=keys, lineterminator="\n", restval="")
        wr.writeheader()
        wr.writerows(rows)
for r in prow:
    print(r)
for r in trows:
    if r["triple"] <= 5:
        print(r)
