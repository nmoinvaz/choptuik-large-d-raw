#!/usr/bin/env python3
"""R4 controls (CRITERIA.md) on today's real runs.
   controls_check.py RESULTS_DIR   (holds real_C.json, real_C_mut_swap.json, real_C_mut_noerr.json, real_C_mut_sigpow_*.json)
swap: the finite and the power LOO each rise by >= 10 in windows 0.05 and 0.1.
noerr: the verdict word of every window equals the real run's, and the finite/power ratio of sigma = 1e-6 agrees with that of sigma = 1e-3 to 1e-3 (relative).
Exit 1 if any check fails."""
import json
import sys

d = sys.argv[1]
real = json.load(open(f"{d}/real_C.json"))
sw = json.load(open(f"{d}/real_C_mut_swap.json"))
ne = json.load(open(f"{d}/real_C_mut_noerr.json"))
s3 = json.load(open(f"{d}/real_C_mut_sigpow_0_1e-3.json"))
bad = 0
print("swap (rows 3.0475 and 3.062 swapped): LOO after / before")
for w in ("0.05", "0.1"):
    rf, rp = sw[w]["score_finite"] / real[w]["score_finite"], sw[w]["score_power"] / real[w]["score_power"]
    ok = rf >= 10 and rp >= 10
    bad += not ok
    print(f"  window {w}: finite x{rf:.3g}, power x{rp:.3g}  bar >= 10 each: {'PASS' if ok else 'FAIL'}")
print("noerr (sigma = 1e-6 on every row):")
for w in ne:
    same = ne[w]["verdict"] == real[w]["verdict"]
    q1 = ne[w]["score_finite"] / ne[w]["score_power"]
    q2 = s3[w]["score_finite"] / s3[w]["score_power"]
    rel = abs(q1 / q2 - 1)
    ok = same and rel < 1e-3
    bad += not ok
    print(f"  window {w}: verdict {ne[w]['verdict']} (real {real[w]['verdict']}); ratio(1e-6)/ratio(1e-3) - 1 = {rel:.2e}  bars same word and < 1e-3: {'PASS' if ok else 'FAIL'}")
print("failures:", bad)
sys.exit(1 if bad else 0)
