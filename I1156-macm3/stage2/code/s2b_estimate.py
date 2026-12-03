#!/usr/bin/env python3
"""#1156 stage 2, follow-up (b): the cost estimate of the width-0.5 jobs at dx 1e-4 at D 24.07972 and 30.068824.

    python3 s2b_estimate.py S2_VERDICT STAGE2_DIR OUT_CSV

Model: wall = evolutions x seconds per evolution x machine factor. Seconds per evolution at dx 1e-4: the measured D
30.068824 dx 1e-4 width-1 job on dh170-fedora's 8 threads (s2_jobs.csv: wall over n_runs). Evolutions: the same D's
width-0.5 job at dx 2e-4 (s2_jobs.csv n_runs). Machine factor: the profiled double-double cost per point and RK stage
at dx 1e-4 (constraints + rhs, STAGE2_DIR/smoke2/prof*.log, s2b/prof*.log) over dh170's 8 threads'. An estimate, not a bound.
"""
import csv
import os
import re
import sys

jobs = {(float(r["D"]), float(r["dx"]), float(r["width"])): r
        for r in csv.DictReader(open(os.path.join(sys.argv[1], "s2_jobs.csv")))}
ref = jobs[(30.068824, 1e-4, 1.0)]
per_evo = float(ref["wall_s"]) / int(ref["n_runs"])
PROF = {"dh170-fedora, 8 threads": "smoke2/prof_dh170_t8.log", "macbook-air-m3, 4 threads": "smoke2/prof4.log",
        "dh370-fedora, 4 threads (profiled beside its other lanes)": "smoke2/prof_dh370_t4.log",
        "dh170-fedora, 6 threads (profiled beside two runners)": "s2b/prof_dh170_t6.log"}
ns = {}
for m, f in PROF.items():
    line = next(x for x in open(os.path.join(sys.argv[2], f)) if x.startswith("dx 0.0001"))
    c, h = map(float, re.search(r"dd constraints ([\d.]+), dd rhs ([\d.]+)", line).groups())
    ns[m] = c + h
base = ns["dh170-fedora, 8 threads"]
rows = []
for D in (24.07972, 30.068824):
    n = int(jobs[(D, 2e-4, 0.5)]["n_runs"])
    for m in PROF:
        s = n * per_evo * ns[m] / base
        rows.append(dict(D=D, dx=1e-4, width=0.5, machine=m, evolutions=n, s_per_evolution_dh170_t8=f"{per_evo:.1f}",
                         ns_per_point=f"{ns[m]:g}", factor=f"{ns[m] / base:.3f}", estimate_s=round(s),
                         estimate_h=f"{s / 3600:.2f}"))
with open(sys.argv[3], "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
for r in rows:
    print(r)
