#!/usr/bin/env python3
"""#1221 discrepancy: err_xcheck_M of each record vs the first pending dDelta of the tail's h13 re-converge and vs the realized
M 32 -> M 48 shift T_M.    ~/venv/bin/python -I xcheckM_check.py RAW tail_rows.csv"""
import csv, json, os, sys
RAW, CSV = sys.argv[1:3]
print(f"{'folder':58s} {'err_xcheck_M':>12s} {'first pending':>14s} {'T_M (realized)':>14s} {'xM/T_M':>9s} {'xM/err_sum':>10s}")
for r in csv.DictReader(open(CSV)):
    d = os.path.join(RAW, r["folder"])
    tl = [json.loads(x) for x in open(os.path.join(d, "tail", "release_ls.jsonl")) if x.strip()]
    first = [t for t in tl if t["harm"] == 13][0]["dDelta_full"]
    xm, tm, es = float(r["err_xcheck_M"]), float(r["T_M"]), float(r["err_sum"])
    print(f"{r['folder']:58s} {xm:12.4e} {first:+14.4e} {tm:+14.4e} {xm / tm:9.3g} {xm / es:10.4f}")
