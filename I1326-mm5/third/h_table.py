#!/usr/bin/env python3
"""One markdown row per harmonic of release_ls runs: h_table.py RUN_DIR [RUN_DIR ...] (later runs override earlier ones).

A harmonic is released only where a record says done; "not released" is release_ls's own line in rls.log."""
import json
import os
import sys

rows, refused = {}, set()
for d in sys.argv[1:]:
    with open(os.path.join(d, "rls.log")) as fh:
        log = fh.read()
    with open(os.path.join(d, "release_ls.jsonl")) as fh:
        for r in map(json.loads, fh):
            if "outer" not in r:
                continue
            k = r["harm"]
            row = rows.setdefault(k, {"released": False, "steps": 0})
            if r.get("accepted"):
                row.update(Delta=r["Delta"], F=r["F_new"], dh=r["dh"], dD=r["dDelta_full"], lam=r["lam"])
                row["steps"] += 1
            if r.get("done"):
                row.update(released=True, F=r["F"], dh=r["dh"], dD=r["dDelta_full"], lam=None)
            if f"harmonic {k} not released" in log:
                refused.add(k)

print("| harmonic | steps taken | Delta | target max\\|F\\| | last step in the harmonic | its dDelta | released |")
print("| --- | --- | --- | --- | --- | --- | --- |")
delta = None
for k in sorted(rows):
    r = rows[k]
    delta = r.get("Delta", delta)
    state = "yes" if r["released"] else "no: not released by the rule" if k in refused else "no: running or stopped"
    step = f"{r['dh']:.2e}" + (f" (taken at lam {r['lam']:g})" if r.get("lam") else " (not taken)")
    print(f"| {k} | {r['steps']} | {delta[:21] if delta else '-'} | {r['F']:.1e} | {step} | {r['dD']:+.1e} | {state} |")
