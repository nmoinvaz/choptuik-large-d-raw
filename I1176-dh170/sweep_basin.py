#!/usr/bin/env python3
"""Expected machine-hours of the full-system polish of the pinned rows, from the measured convergence rate by D.

    python3 -I sweep_basin.py DELTA_ALL.csv RAW REV [CAP_S]      (REV e.g. origin/main; CAP_S per-job cap, 300)

Rates and times are I940-dh610/qd_window.jsonl's full-mode records at plan_tol 1e-32 (pin 5 and pin 7 states at
D 67.74-73.1, dh610, the code and flags of the pilot, mutated runs left out). A bin's rate is the fraction of its records that
converged, a measurement over that bin's D grid, not an interval; the pinned rows of delta_all.csv with D <= 73 (#1176's range) fall in the same bins.
A failed record costs its seconds, to the 10-step stop or a stalled step; with a cap, a record that takes longer than the cap
is stopped at the cap and counts as failed. Output is an estimate for planning, not a prediction for a given row.
"""
import csv
import json
import subprocess
import sys
from collections import defaultdict

csv_path, raw, rev = sys.argv[1:4]
cap = float(sys.argv[4]) if len(sys.argv) > 4 else 300.0
edges = [67.0, 68.7, 69.7, 70.7, 71.7, 72.7, 73.5]

blob = subprocess.run(["git", "-C", raw, "show", f"{rev}:I940-dh610/qd_window.jsonl"], capture_output=True, check=True).stdout
recs = [json.loads(line) for line in blob.decode().splitlines()]
recs = [r for r in recs if r["mode"] == "full" and r["plan_tol"] == 1e-32 and not r.get("mutate")]


def b(d):
    return next(i for i in range(len(edges) - 1) if edges[i] <= d < edges[i + 1])


rows = [r for r in csv.DictReader(open(csv_path)) if r["kind"] == "pinned" and not r["err_kind"].startswith("kernel") and float(r["D"]) <= 73.0]
nrow = defaultdict(int)
for r in rows:
    nrow[b(float(r["D"]))] += 1
print(f"I940 full-mode records {len(recs)}, pinned rows {len(rows)}, cap {cap:.0f} s")
conv_s = [r["seconds"] for r in recs if r["conv"]]
print(f"converged records: {len(conv_s)}, seconds min {min(conv_s)} median {sorted(conv_s)[len(conv_s) // 2]} max {max(conv_s)}")
print(f"{'D bin':>13s} {'rows':>5s} {'#940 n':>7s} {'conv':>5s} {'rate':>5s} {'s conv':>7s} {'s fail':>7s} {'job-h':>7s} "
      f"{'job-h cap':>9s} {'rows done':>9s}")
tot = totc = done = 0.0
for i in range(len(edges) - 1):
    rs = [r for r in recs if b(r["D"]) == i]
    if not rs:
        print(f"{edges[i]:6.1f}-{edges[i + 1]:5.1f} {nrow[i]:5d}  no records")
        continue
    ok = [r for r in rs if r["conv"]]
    bad = [r for r in rs if not r["conv"]]
    p = len(ok) / len(rs)
    sc = sum(r["seconds"] for r in ok) / len(ok) if ok else 0.0
    sf = sum(r["seconds"] for r in bad) / len(bad) if bad else 0.0
    cost = nrow[i] * (p * sc + (1 - p) * sf) / 3600
    # with the cap: every record's time is min(seconds, cap) and one over the cap counts as failed
    pc = sum(1 for r in rs if r["conv"] and r["seconds"] <= cap) / len(rs)
    costc = nrow[i] * sum(min(r["seconds"], cap) for r in rs) / len(rs) / 3600
    tot += cost
    totc += costc
    done += nrow[i] * pc
    print(f"{edges[i]:6.1f}-{edges[i + 1]:5.1f} {nrow[i]:5d} {len(rs):7d} {len(ok):5d} {p:5.2f} {sc:7.0f} {sf:7.0f} {cost:7.2f} "
          f"{costc:9.2f} {nrow[i] * pc:9.0f}")
print(f"{'all':>13s} {sum(nrow.values()):5d} {'':7s} {'':5s} {'':5s} {'':7s} {'':7s} {tot:7.2f} {totc:9.2f} {done:9.0f}")
