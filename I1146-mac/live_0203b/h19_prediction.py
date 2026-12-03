#!/usr/bin/env python3
"""Pre-registration for D 50000's h19 (#1146): the stage's shift, rule (b) at h19 and the end of outer 0. Written before h19's
first number exists (h19 outer 0 started at 06:39:56 UTC, 2026-12-03). Extrapolations from D 10000 and D 20000, not fits.
Candidates for |s_19| at D 50000:
  A  the references' h17 -> h19 falls applied to D 50000's s_17;
  B  D 20000's |s_19|, |s_21|, |s_23| scaled by the node polynomial ratio w(50000)/w(20000) (node_model.py);
  C  D 10000's |s_19|, |s_21|, |s_23| scaled by w(50000)/w(10000).
B and C treat h19-h23 as a floor that scales with the patch error; that is an assumption, not established.
Usage: python3 h19_prediction.py far_shifts.csv far_shifts_D50000_0203b.csv rls.log"""
import csv
import os
import re
import sys
from datetime import datetime, timedelta

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from node_model import w  # noqa: E402

BAR_10 = 2.10e-26  # bar/10 of stop_rule_D*.log
DDELTA = 1e-25

rows = {}
for path in sys.argv[1:3]:
    for r in csv.DictReader(open(path)):
        if r["M"] == "48":
            rows[(int(r["D"]), int(r["harm"]))] = float(r["shift"])
log = open(sys.argv[3]).read()

s17 = abs(rows[(50000, 17)])
falls = {D: abs(rows[(D, 19)] / rows[(D, 17)]) for D in (10000, 20000)}
rho_pre = max(falls.values())
limit = rho_pre * s17
print(f"D 50000 |s_17| {s17:.4e}; h17 -> h19 falls: D 10000 {falls[10000]:.4e}, D 20000 {falls[20000]:.4e}; "
      f"rho_pre {rho_pre:.4e}; rule (b) limit at h19 = rho_pre |s_17| = {limit:.4e}")

cand = []
for D, f in falls.items():
    cand.append((f"A fall of D {D}", f * s17))
for D in (20000, 10000):
    ratio = w(50000, 48) / w(D, 48)
    for h in (19, 21, 23):
        cand.append((f"{'B' if D == 20000 else 'C'} |s_{h}| of D {D} x w ratio {ratio:.4f}", abs(rows[(D, h)]) * ratio))
print(f"\n{'candidate':<44} {'|s_19|':>11} {'(b)':>6}")
for name, v in cand:
    print(f"{name:<44} {v:11.3e} {('pass' if v <= limit * (1 + 1e-9) else 'FAIL'):>6}")
vals = [v for _, v in cand]
lo, hi = min(vals), max(vals)
print(f"\nbracket |s_19| {lo:.2e} to {hi:.2e}; rule (b) limit {limit:.4e} is {'inside' if lo <= limit <= hi else 'outside'} it; "
      f"candidates above the limit: {sum(v > limit * (1 + 1e-9) for v in vals)} of {len(vals)} "
      f"(A's upper end is the limit by construction)")
print(f"rule (a): tail at most hi x rho/(1-rho), rho up to D 50000's own fall 6.619e-02: "
      f"{hi * 6.619e-02 / (1 - 6.619e-02):.2e} against bar/10 {BAR_10:.2e} ({BAR_10 / (hi * 6.619e-02 / (1 - 6.619e-02)):.0f}x margin)")
print(f"h19 outer 0 dDelta_full expected = s_19 + carried pending +4.88e-49 = at most {hi:.2e} in size, against --ddelta {DDELTA:.0e}: "
      f"no step, released at outer 0 ({DDELTA / hi:.0f}x margin); the same as D 10000 and D 20000, whose h19-h23 took 0 steps")

# end of outer 0: the target-step seconds of the earlier stages (rls.log, 'harmonic-N step ... (N s)')
steps = {m.group(1) + " " + m.group(2): int(m.group(3)) for m in re.finditer(
    r"h(\d+) outer (\d+): target \|F\| [0-9.e+-]+, harmonic-\d+ step [0-9.e+-]+ \((\d+) s\)", log)}
st = re.search(r"h19 outer 0 \(qq Jacobian\) starts (\d\d:\d\d:\d\d) UTC", log).group(1)
start = datetime(2026, 12, 3, *map(int, st.split(":")))
print(f"\nh19 outer 0 starts {st} UTC. Target-step seconds of earlier outers (stage, outer): "
      + ", ".join(f"h{k.split()[0]} o{k.split()[1]} {v} s" for k, v in steps.items() if k in ("15 0", "17 0", "17 1")))
for name, key in (("no preconditioner rebuild, as h15 outer 0 and h17 outer 1", ("15 0", "17 1")),
                  ("with a rebuild, as h17 outer 0", ("17 0",))):
    ends = [start + timedelta(seconds=steps[k]) for k in key]
    print(f"  {name}: ends {' to '.join(f'{e:%H:%M} UTC' for e in sorted(ends))}")
print("  which case applies is not established: h15 outer 0 did not rebuild, h17 outer 0 did")
