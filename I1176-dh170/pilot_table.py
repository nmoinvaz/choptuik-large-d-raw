#!/usr/bin/env python3
"""Per-record table of the pilot: python3 -I pilot_table.py DELTA_ALL.csv REC.jsonl [REC.jsonl ...]  (needs mpmath).

For each record: mode, plant, converged, steps, seconds, |F| of the start and the end, the last step's |dDelta| (the
floor the step gives; the polished Delta is not better than that), the polished Delta to 30 digits, and its
difference from the stored row's Delta in units of the row's err. Rows match by D; the stored Delta is the CSV's string.
"""
import csv
import json
import sys

import mpmath as mp

mp.mp.dps = 80
rows = {float(r["D"]): r for r in csv.DictReader(open(sys.argv[1]))}
print(f"{'rec':14s} {'D':>10s} {'mode':6s} {'plant':>8s} {'conv':>5s} {'it':>3s} {'s':>4s} {'F start':>9s} {'F end':>9s} "
      f"{'last |dD|':>10s} {'Delta polished':>34s} {'pol-stored':>11s} {'/err':>9s} err (kind)")
for path in sys.argv[2:]:
    for line in open(path):
        r = json.loads(line)
        row = rows[min(rows, key=lambda d: abs(d - r["D"]))]
        d = sum((mp.mpf(p) for p in r["Delta_q"]), mp.mpf(0))
        diff = d - mp.mpf(row["Delta"])
        err = mp.mpf(row["err"])
        last = [h["dDelta"] for h in r["hist"] if h.get("dDelta") is not None]
        print(f"{path[4:-6]:14s} {r['D']:10.6f} {r['mode']:6s} {r['plant']:8.1e} {str(r['conv']):>5s} {r['steps']:3d} {r['seconds']:4d} "
              f"{r['hist'][0]['F']:9.2e} {r['F']:9.2e} {abs(last[-1]) if last else float('nan'):10.2e} {mp.nstr(d, 30):>34s} "
              f"{mp.nstr(diff, 4):>11s} {mp.nstr(diff / err, 4):>9s} {row['err']} ({row['err_kind']})")
