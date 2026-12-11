#!/usr/bin/env python3
"""R3 bars (CRITERIA.md) from blind_check.py's json: A1 |F - measured| <= stored spread at all rows; A2 sign negative at >= 12 of 14.
   blind_bars.py blind_X.json blind_X_shift.json"""
import json, sys
o = json.load(open(sys.argv[1])); s = json.load(open(sys.argv[2]))
print("D        meas        | F: diff       /spread  /sigR      /sigC   /sigS   inside | P diff/spread | Q diff/spread | L diff/spread")
a1 = 0; neg = 0
for r in o:
    f = r["fam"]["F"]
    a1 += abs(f["diff"]) > f["spread"]; neg += f["diff"] < 0
    print(f"{r['D']:<8} {r['Delta']:.8f} | {f['diff']:+.3e} {f['diff_over_spread']:+.3f} {f['diff_over_sigma']['R']:+.2e} {f['diff_over_sigma']['C']:+.2f} {f['diff_over_sigma']['S']:+.4f} {str(f['inside_spread']):5} | "
          + " | ".join(f"{r['fam'][x]['diff']:+.2e} {r['fam'][x]['diff_over_spread']:+.2f}" for x in ("P", "Q", "L")))
n = len(o)
print(f"rows {n}")
print(f"A1 (|F - meas| <= spread at all {n}): rows over the spread = {a1} -> {'PASS' if a1 == 0 else 'FAIL'}")
print(f"A2 (sign of F - meas negative at >= {n-2} of {n}): negative at {neg} -> {'PASS' if neg >= n - 2 else 'FAIL'}")
z0 = max(abs(f["diff_over_sigma"]["C"]) for r in o for f in r["fam"].values()); z1 = max(abs(f["diff_over_sigma"]["C"]) for r in s for f in r["fam"].values())
print(f"shift control: max |diff/sigma_C| {z0:.4g} -> {z1:.4g} -> {'PASS (raised)' if z1 > z0 else 'FAIL'}")
# the F measure per window/model as blind_check stores it
fail = (a1 != 0) + (neg < n - 2) + (z1 <= z0)
print("F diff (pred - meas) over fit choices, min..max, at each D:")
for r in o:
    v = list(r["fam"]["F"]["diff_all"].values()); print(f"  {r['D']:<8} {min(v):+.3e} .. {max(v):+.3e}")
sys.exit(1 if fail else 0)
