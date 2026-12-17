#!/usr/bin/env python3
"""offsets.py H MAP N [--plant J] [--mutate window|mixed] : the chart offsets at a renewal's six anchors, and their bars.

H is the walk's folder (h22), MAP the renewal's chart map (lines "K PATH", the points N-6 .. N-1 re-solved on the new chart),
N the first point after the renewal. For each anchor K, delta(K) = Delta_new(K) - Delta_old(K), with Delta_old the walk's record
(lane_tools.py jpath without a map) and Delta_new the map's, in Decimal at 60 digits from Delta_str. Bars, written before any
renewal ran:
  O1 (smooth): |d5| <= 5e-11, d5 = sum over j = 0..5 of (-1)^j C(5, j) delta(N - 1 - j), the fifth difference of the offsets
     over the six anchors. The bar is the walk check's: on the old walk W10-W56 the fifth difference of Delta has rms
     1.8e-12 and largest 4.95e-12, so a smooth offset leaves d5 near 3e-12 and a jump of one anchor by 5e-11 fails.
  O2 (size): 2.2e-9 <= delta(K) <= 9.2e-9 at every anchor, the three trials' fresh-minus-kept offsets (W13 +4.375e-9, W16
     +4.580e-9, W19 +4.4725e-9, three charts designed at D 3.0105-3.0103) widened to half the least and twice the largest.
Prints one line per anchor, the differences, then "offsets yes ..." (exit 0) or "offsets no ..." (exit 1).
Controls (each must exit 1): --plant 6e-11 adds 6e-11 to Delta_new(N-1), whose weight in d5 is 1 (O1); --mutate window puts
Delta_new(N-1) at Delta_old + 1e-8 (O2); --mutate mixed reads anchor N-6 from the old chart, a build or walk check that mixed
the two charts (O1 and O2).
"""
import json
import os
import sys
from decimal import Decimal, getcontext
from math import comb

getcontext().prec = 60
args = sys.argv[1:]


def opt(name, default):
    if name not in args:
        return default
    i = args.index(name)
    v = args[i + 1]
    del args[i:i + 2]
    return v


plant = Decimal(opt("--plant", "0"))
mutate = opt("--mutate", "")
H, MAP, N = os.path.abspath(args[0]), os.path.abspath(args[1]), int(args[2])
os.environ["LANE_MAP"] = os.path.join(H, "no_map_read_by_offsets.txt")  # the walk's own records
if os.path.exists(os.environ["LANE_MAP"]):
    raise SystemExit(f"{os.environ['LANE_MAP']} exists")
sys.path.insert(0, H)
import lane_tools  # noqa: E402

anchors = list(range(N - 6, N))
new = {}
for ln in open(MAP):
    ln = ln.split("#")[0].split()
    if ln:
        new[int(ln[0])] = ln[1] if os.path.isabs(ln[1]) else os.path.join(H, ln[1])
if sorted(new) != anchors:
    print(f"offsets no: the map lists points {sorted(new)}, not {anchors}")
    sys.exit(1)
dv = lambda p: Decimal(json.load(open(p))["Delta_str"])  # noqa: E731
old = {k: dv(lane_tools.jpath(k)) for k in anchors}
nw = {k: dv(new[k]) for k in anchors}
nw[N - 1] += plant
if mutate == "window":
    nw[N - 1] = old[N - 1] + Decimal("1e-8")
elif mutate == "mixed":
    nw[N - 6] = old[N - 6]
elif mutate:
    raise SystemExit(f"unknown --mutate {mutate}")
delta = {k: nw[k] - old[k] for k in anchors}
d5 = lambda f: sum((-1) ** j * comb(5, j) * f[N - 1 - j] for j in range(6))  # noqa: E731
lo, hi, bar = Decimal("2.2e-9"), Decimal("9.2e-9"), Decimal("5e-11")
for k in anchors:
    print(f"point {k} W{k - 1} D {lane_tools.dstr(k)}: new {nw[k]} old {old[k]} offset {float(delta[k]):+.6e}")
o1 = abs(d5(delta)) <= bar
o2 = all(lo <= delta[k] <= hi for k in anchors)
spread = max(delta.values()) - min(delta.values())
print(f"d5 of the offsets {float(d5(delta)):+.3e} (bar {bar}), d5 of Delta new {float(d5(nw)):+.3e}, old {float(d5(old)):+.3e}; "
      f"offsets {float(min(delta.values())):.4e} to {float(max(delta.values())):.4e} (spread {float(spread):.3e}, window {lo} to {hi})")
tags = (["plant", str(plant)] if plant else []) + (["mutate", mutate] if mutate else [])
print("offsets", "yes" if o1 and o2 else "no", "O1", "pass" if o1 else "FAIL", "O2", "pass" if o2 else "FAIL", *tags)
sys.exit(0 if o1 and o2 else 1)
