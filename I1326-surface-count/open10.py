#!/usr/bin/env python3
"""Area 10's open part, w <= 0.4 and A >= 5.65: each tried point without a value, with its tries and the smallest Taylor
step its tune logs report (a log line every 50 steps, so a lower one can be missed). Also the smallest step among the
valued points' logs, for comparison. Reads count/gap10."""
import glob
import os
import re
import sys

OUT = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-1326hw/solver/inner_stokes")
import third_zero as T  # noqa: E402

STEP = re.compile(r"numerics \w+ t [\d.]+ h ([\d.e+-]+) steps")


def steps(a, w):
    hs = []
    for f in glob.glob(f"{OUT}/count/gap10/pts/p{a:.6f}_{w:.6f}_*.log"):
        with open(f) as fh:
            hs += [float(m.group(1)) for m in map(STEP.search, fh) if m]
    return hs


key, val, why = T.read_points([f"{OUT}/count/gap10/g_grid.jsonl"], {})
open_ = sorted(k for k in key if k[0] >= 5.65 - 1e-9 and k[1] <= 0.4 + 1e-9 and k not in val)
print("A,w,tries,smallest_logged_step,status,reason")
low = []
for a, w in open_:
    hs = steps(a, w)
    tries = len(glob.glob(f"{OUT}/count/gap10/pts/p{a:.6f}_{w:.6f}_*.log"))
    low += [(min(hs), a, w)] if hs else []
    print(f"{a},{w},{tries},{f'{min(hs):.2e}' if hs else ''},{key[(a, w)]['status']},{why.get((a, w), '')}")
good = [min(h) for h in (steps(*k) for k in val) if h]
h, a, w = min(low)
print(f"# {len(open_)} tried points without a value; smallest logged step {h:.2e} at A {a} w {w}; among the "
      f"{len(good)} valued points with a step line, the smallest is {min(good):.2e}")
