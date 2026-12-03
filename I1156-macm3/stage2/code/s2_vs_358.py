#!/usr/bin/env python3
"""#1156 stage 2 against #358 stage 2: the jobs both ran (same D, dx, width), double-double (#1156) against float64
(#358), on the same driver and data.

    python3 s2_vs_358.py VERDICT_1156 VERDICT_358 OUT_CSV

Reads each VERDICT dir's s2_jobs.csv (i1156_s2_verdict.py and p358_verdict.py). Writes per shared job: the relative
difference of the bracket's lower end A_lo, and the differences of rule R and of rule G (double-double minus float64).
"""
import csv
import os
import sys


def load(d):
    out = {}
    for r in csv.DictReader(open(os.path.join(d, "s2_jobs.csv"))):
        if r.get("status") == "done":
            out[(float(r["D"]), float(r["dx"]), float(r["width"]))] = r
    return out


a, b = load(sys.argv[1]), load(sys.argv[2])
rows = []
for k in sorted(set(a) & set(b)):
    x, y = a[k], b[k]
    fx = lambda r, c: float(r[c]) if r[c] not in ("", "nan") else float("nan")  # noqa: E731
    rows.append(dict(D=k[0], dx=k[1], width=k[2], A_lo_dd=x["A_lo"], A_lo_f64=y["A_lo"],
                     A_lo_rel_diff=f"{(fx(x, 'A_lo') - fx(y, 'A_lo')) / fx(y, 'A_lo'):+.3e}",
                     ruleR_dd=x["ruleR"], ruleR_f64=y["ruleR"], ruleR_diff=f"{fx(x, 'ruleR') - fx(y, 'ruleR'):+.4f}",
                     gamma_dd=x["gamma_fit"], gamma_f64=y["gamma_fit"],
                     gamma_diff=f"{fx(x, 'gamma_fit') - fx(y, 'gamma_fit'):+.4f}"))
with open(sys.argv[3], "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
for r in rows:
    print(r)
