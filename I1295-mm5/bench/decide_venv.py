#!/usr/bin/env python3
"""decide_venv.py DIR [--mutate=slow|none] : t5's m393 item 3. The lanes resume on venv-1274 when old_1's t_call is at least 10% below the
mean of base_1's and base_2's, else on venv-1294. Prints the numbers and the venv path; a missing old_1 gives venv-1294.
--mutate=slow sets old_1's t_call to 0.95 of the mean (must give venv-1294); --mutate=none drops old_1 (must give venv-1294)."""
import json, os, sys
d = sys.argv[1]
mut = next((a.split("=")[1] for a in sys.argv if a.startswith("--mutate=")), "")
home = os.path.expanduser("~/Source")
def tc(n):
    try:
        return float(json.load(open(f"{d}/{n}.json"))["t_call"])
    except (OSError, KeyError, ValueError):
        return None
b1, b2, o = tc("base_1"), tc("base_2"), tc("old_1")
if b1 is None or b2 is None:
    print("base_1 or base_2 missing: no decision"); sys.exit(2)
mean = (b1 + b2) / 2
if mut == "slow" and o is not None: o = 0.95 * mean
if mut == "none": o = None
if o is None:
    print(f"base_1 {b1:.1f} s, base_2 {b2:.1f} s, mean {mean:.1f} s, old_1 none: venv-1294 (rule needs old_1)")
    print(f"{home}/venv-1294"); sys.exit(0)
r = o / mean
v = "venv-1274" if o <= 0.9 * mean else "venv-1294"
print(f"base_1 {b1:.1f} s, base_2 {b2:.1f} s, mean {mean:.1f} s, old_1 {o:.1f} s, old_1/mean {r:.3f} (venv-1274 when at most 0.900): {v}")
print(f"{home}/{v}")
