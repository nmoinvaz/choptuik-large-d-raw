#!/usr/bin/env python3
"""h17 outer 1 and the stage's shift against the pre-registered prediction and the time band (#1146, comment 7349713087).
Usage: h17_outer1.py nk.jsonl release_ls.jsonl rls.log"""
import json
import math
import re
import sys
from datetime import datetime, timedelta
from decimal import Decimal, getcontext

getcontext().prec = 60
nk = [json.loads(l) for l in open(sys.argv[1]) if l.strip()]
rl = [json.loads(l.replace("NaN", "null")) for l in open(sys.argv[2]) if l.strip()]
log = open(sys.argv[3]).read()

h15 = [r for r in rl if r["harm"] == 15]
h17 = [r for r in rl if r["harm"] == 17]
o0, o1 = h17[0], h17[1]
solve = {r["tag"]: r for r in nk if r.get("event") == "solve"}
t1 = solve["h17 outer 1 target"]
print("consistency: outer 1 nk target dDelta", t1["dDelta"], " release_ls dDelta_full", o1["dDelta_full"],
      " equal:", t1["dDelta"] == o1["dDelta_full"])

# outer 1 against the prediction
lo, hi = -8.6e-26, -1.1e-26
d1 = o1["dDelta_full"]
inside = lo <= d1 <= hi
print(f"\nouter 1 dDelta_full {d1:+.4e}; predicted {lo:.1e} to {hi:.1e}: {'inside' if inside else 'OUTSIDE'}; "
      f"|d| is {math.log10(abs(hi) / abs(d1)):.2f} decades below the band's lower end in size, sign "
      f"{'as predicted' if d1 < 0 else 'opposite'}")
print(f"outer 1 / outer 0 pending contraction {d1 / o0['dDelta_full']:+.3e} (prediction: above 0.42 for a floor; h15 at D 50000: "
      f"{h15[1]['dDelta_full'] / h15[0]['dDelta_full']:.3f})")
print(f"F entering outer 0 {o0['F']:.3e}, leaving outer 0 {o0['F_new']:.3e}; h15: {h15[0]['F']:.3e} -> {h15[0]['F_new']:.3e}")
print(f"outcome: released_by {o1.get('released_by')!r}, done {o1.get('done')}, taken steps at h17: "
      f"{sum(1 for r in h17 if r.get('accepted'))}; |dDelta| {abs(d1):.2e} against --ddelta 1e-25: "
      f"{'released' if abs(d1) <= 1e-25 else 'above'}; verdict on the outcome (released at outer 1 after one taken step): "
      f"{'OK' if o1.get('done') and sum(1 for r in h17 if r.get('accepted')) == 1 else 'NOT AS PREDICTED'}")

# the stage's moves, from the 40-digit Delta strings
D_before = Decimal([r for r in h15 if r.get("accepted")][-1]["Delta"])
D_after = Decimal([r for r in h17 if r.get("accepted")][-1]["Delta"])
taken = D_after - D_before
carried = Decimal(h15[-1]["dDelta_full"])
pending = Decimal(d1)
s17 = taken + pending - carried
print(f"\nDelta move of the stage (taken) {float(taken):+.4e}; predicted -2.37e-25, ratio {float(taken) / -2.37e-25:.3f}")
print(f"shift s_17 = taken + pending - carried = {float(taken):+.4e} {float(pending):+.3e} {float(-carried):+.4e} = {float(s17):+.4e}")
blo, bhi = -1.23e-25, -4.9e-26
print(f"bookkept shift predicted {blo:.2e} to {bhi:.2e}: {'inside' if blo <= float(s17) <= bhi else 'OUTSIDE'}; "
      f"{abs(float(s17)) / abs(bhi) - 1:+.2%} in size against the band's small end {bhi:.2e}")
own0 = float(Decimal(o0["dDelta_full"]) - carried)
print(f"own shift at outer 0 {own0:+.4e} (predicted -3.76e-26, ratio {own0 / -3.76e-26:.3f}); outer 1 pending {d1:+.3e} "
      f"(predicted {lo:.1e} to {hi:.1e}); the sum lands on the band's small end because the two misses have opposite sign")

# rule (b)
s15 = -7.510260e-25
rho_pre = 4.8758e-02
print(f"\nrule (b) at h17: fall |s_17/s_15| {abs(float(s17)) / abs(s15):.4f} against rho_pre {rho_pre} (limit {rho_pre * abs(s15):.4e}): "
      f"{'pass' if abs(float(s17)) <= rho_pre * abs(s15) else 'FAIL'}; forecast table row pending_1 = 0: FAIL")

# time
st = re.search(r"h17 outer 1 \(qq Jacobian\) starts (\d\d:\d\d:\d\d) UTC", log).group(1)
tot = float(re.search(r"h17 outer 1: target \|F\| [0-9.e+-]+, harmonic-17 step [0-9.e+-]+ \((\d+) s\)", log).group(1))
start = datetime(2026, 12, 3, *map(int, st.split(":")))
end = start + timedelta(seconds=tot)
print(f"\nouter 1: starts {st} UTC, {tot:.0f} s, ends {end:%H:%M:%S} UTC (nk target solve stamped {t1['utc']}); "
      f"{t1['products']} products, {t1['s']:.2f} s, {t1['t_jvp'] / t1['products']:.1f} s per product, refreshed {t1['refreshed']}")
for name, hh, mm in (("early", 4, 57), ("middle", 5, 47), ("late", 6, 40)):
    e = datetime(2026, 12, 3, hh, mm)
    print(f"  band {name} {hh:02d}:{mm:02d} UTC: actual end minus band end {(end - e).total_seconds():+.0f} s")
print("  band basis: 10-20 products at 538.6-577.6 s plus 264 s; actual products", t1["products"])
