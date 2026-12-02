#!/usr/bin/env python3
"""#358 stage 2: the bisections that stopped on a failed evolution (p358_evolve_v4.py exit 4, a run of status < 0).

    python3 failed_runs.py RUN_DIR OUT.csv

For every s2_*_bisect.jsonl without its _result.json: runs, the failed run's A, t and status, the bracket of the
runs before it (largest dispersing A, smallest collapsing A) and its relative width. Exit 1 if a bisection without a
result has no failed run (then it stopped for another reason, to be read from its log).
"""
import csv
import glob
import json
import os
import sys

run_dir, out = sys.argv[1:3]
rows, ok = [], True
for f in sorted(glob.glob(os.path.join(run_dir, "s2_*_bisect.jsonl"))):
    job = os.path.basename(f)[:-len("_bisect.jsonl")]
    if os.path.exists(os.path.join(run_dir, job + "_result.json")):
        continue
    rs = [json.loads(x) for x in open(f) if x.strip()]
    bad = [r for r in rs if r["status"] < 0]
    ok &= bool(bad)
    good = [r for r in rs if r["status"] >= 0]
    lo = max(r["A"] for r in good if r["status"] == 0)
    hi = min(r["A"] for r in good if r["status"] > 0)
    rows.append(dict(job=job, runs=len(rs), failed_runs=len(bad), failed_A=repr(bad[0]["A"]) if bad else "",
                     failed_status=bad[0]["status"] if bad else "", failed_t=f"{bad[0]['t']:.4f}" if bad else "",
                     A_lo=repr(lo), A_hi=repr(hi), rel_bracket=f"{(hi - lo) / lo:.2e}"))
    print(rows[-1])
with open(out, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
sys.exit(0 if ok else 1)
