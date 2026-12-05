#!/usr/bin/env python3
"""err_sum of the M 48 direct solves from D 267 down, the stored ones (from the Delta table, 2 digits as stored there) and the
below250 pilots' records, so that a rise at the low-D end is seen as a rise (t5, #1177).

    python3 -I errsum_trend.py RAW [--mutate=drop267]

RAW holds the pilots' folders (I1177-mm5/below250/D<D>/record.jsonl). The stored rows are those of delta_all_a6c12a59.csv (beside
this file) with err_kind "ladder err_sum ...", M 48 and 253 <= D <= 267. --mutate=drop267 leaves out D 267 and D 265.08, the two
rows the first desk's "largest stored err_sum 1.4e-20" did not use: the maximum then reads 1.4e-20 and the rise factor
changes, which shows the script's maximum depends on those rows."""
import csv
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = sys.argv[1]
mut = "--mutate=drop267" in sys.argv
rows = []
for r in csv.DictReader(open(f"{HERE}/delta_all_a6c12a59.csv", encoding="utf-8")):
    D = float(r["D"])
    if r["err_kind"].startswith("ladder err_sum") and r["M"] == "48" and 253 <= D <= 267 and abs(D - 259.903) > 1e-9:
        rows.append((D, float(r["err"]), "table"))
if mut:
    rows = [x for x in rows if x[0] not in (267.0, 265.08)]
pilots = []
for d in sorted(os.listdir(f"{RAW}/I1177-mm5/below250"), reverse=True):
    f = f"{RAW}/I1177-mm5/below250/{d}/record.jsonl"
    if d.startswith("D") and os.path.exists(f):
        rec = [json.loads(line) for line in open(f) if line.strip()][-1]
        pilots.append((float(rec["D_str"]), rec["err_sum"], "record"))
        pilots[-1] += (rec["err_xcheck_M"],)
allrows = sorted(rows + [p[:3] for p in pilots], reverse=True)
print("| D | err_sum | from |")
print("|---|---|---|")
for D, e, src in allrows:
    print(f"| {D:.4f} | {e:.2e} | {src} |")
hi = max(e for D, e, _ in rows)
print(f"\nlargest above D 250 ({len(rows)} solves, D 253 to 267): {hi:.2e}")
for p in pilots:
    print(f"D {p[0]:.4f}: err_sum {p[1]:.3e} = {p[1] / hi:.2f} x that largest; err_xcheck_M {p[3]:.3e}")
if len(pilots) >= 2:
    print("each pilot's err_sum over that of the pilot one step up in D: " + ", ".join(f"D {pilots[i + 1][0]:.2f} / D {pilots[i][0]:.2f} = {pilots[i + 1][1] / pilots[i][1]:.2f}" for i in range(len(pilots) - 1)))
