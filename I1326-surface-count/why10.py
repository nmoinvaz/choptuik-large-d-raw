#!/usr/bin/env python3
"""Why area 10's INCOMPLETE cells lack a corner, and how much of the last round ran: why10.py CSV. A cell's corner is
"failed" if it was tried and has no usable value, "untried" if no record names it."""
import csv
import json
import os
import re
import sys

OUT = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
with open(sys.argv[1]) as fh:
    rows = [r for r in csv.DictReader(fh) if r["gap"] == "10"]
with open(f"{OUT}/count/gap10/g_grid.jsonl") as fh:
    tried = {(round(float(d["A"]), 9), round(float(d["w"]), 9)) for d in map(json.loads, fh)}
area = lambda r: (float(r["A1"]) - float(r["A0"])) * (float(r["w1"]) - float(r["w0"]))  # noqa: E731
total = sum(map(area, rows))
share = {"a corner failed": 0.0, "corners only untried": 0.0}
for r in rows:
    if r["class"] != "INCOMPLETE" or (float(r["w1"]) <= 0.4 + 1e-9 and float(r["A0"]) >= 5.65 - 1e-9):
        continue
    bad = [(round(float(a), 9), round(float(w), 9)) for a, w in re.findall(r"\(([\d.]+), ([\d.]+)\):", r["reason"])]
    share["a corner failed" if any(k in tried for k in bad) else "corners only untried"] += area(r)
print("INCOMPLETE outside the open part, share of area 10:")
for k, v in share.items():
    print(f"   {k}: {100 * v / total:.2f}%")
with open(f"{OUT}/count/gap10/last.txt") as fh:
    queued = [tuple(round(float(x), 9) for x in line.split(",")) for line in fh if line.strip()]
print(f"last round: {len(queued)} midpoints queued, {sum(k in tried for k in queued)} tried")
