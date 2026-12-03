#!/usr/bin/env python3
"""#1156 stage 2: split the verdict's job list (i1156_s2_verdict.py guards' non-comment lines) by machine and lane
shape, from the profiles (stage2/smoke2/prof*.log, prof_dh370_t*.log) and t5's machine word:
    dh170_a: the dx 1e-4 job, 8 threads, 1 lane         (dh170-fedora, first)
    dh170_b: dx 4e-4 at D 14, 20, 24, 30, 4 threads, 2 lanes   (dh170-fedora, after dh170_a)
    dh370:   dx 2e-4 at D 24.07972 (widths 1 and 0.5), 4 threads, 1 lane   (dh370-fedora, at most 4 threads)
    m3:      the other dx 2e-4 jobs, then dx 4e-4 at D 4 and 10, 1 thread, 4 lanes   (macbook-air-m3)
Each list keeps the verdict's order (longest first).

    python3 split_jobs.py JOBS_TXT OUT_DIR
"""
import os
import sys

jobs = [ln.split() for ln in open(sys.argv[1]) if ln.strip() and not ln.startswith("#")]
out = {"dh170_a": [], "dh170_b": [], "dh370": [], "m3": []}
for j in jobs:
    n, dx, w, cap, p = j
    D = p.split("_")[1]
    if dx == "0.0001":
        out["dh170_a"].append(j)
    elif dx == "0.0004" and D in ("D14", "D20.0437", "D24.0797", "D30.0688"):
        out["dh170_b"].append(j)
    elif dx == "0.0002" and D == "D24.0797":
        out["dh370"].append(j)
    else:
        out["m3"].append(j)
assert sum(map(len, out.values())) == len(jobs)
for k, v in out.items():
    with open(os.path.join(sys.argv[2], f"jobs_{k}.txt"), "w") as fh:
        fh.writelines(" ".join(j) + "\n" for j in v)
    print(k, len(v), " ".join(j[4] for j in v))
