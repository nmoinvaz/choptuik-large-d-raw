#!/usr/bin/env python3
"""D 50000's h21 outer 0 (#1146): outcome, dDelta and shift, the stop rule's three rules and verdict, the falls against D, the end time.
There is no pre-registered h21 band (h19's registration, comment 7370528493, ended at h19), so nothing here is a hit or a miss:
each reading is a number against the rule's own bound, and the stop rule's line for h21 is reproduced from the data.
Usage: h21_outer0.py nk.jsonl release_ls.jsonl rls.log far_shifts_D50000_0303b.csv far_shifts.csv stop_rule_D50000.log [--mutate]
Exit 1 when a recomputed rule disagrees with the rule's own printed line (normal run).
--mutate replaces the measured dDelta_full and h21's shift by 3.0e-25 (3x --ddelta); the dDelta reading must then be "above" and
rules (b) and (c) FAIL, and the run exits 1 when one does not (the control that the readings below can flip)."""
import csv
import json
import math
import re
import sys
from datetime import datetime

NK, RL, LOG, CSV50, CSVLO, RULE = sys.argv[1:7]
MUT = "--mutate" in sys.argv
DDELTA = 1e-25
BAR = 2.1e-25

nk = [json.loads(x) for x in open(NK) if x.strip()]
rl = [json.loads(x.replace("NaN", "null")) for x in open(RL) if x.strip()]
log = open(LOG).read()
rule = open(RULE).read()
sh = lambda path: {(int(r["D"]), int(r["harm"])): r for r in csv.DictReader(open(path)) if r["M"] == "48"}
S50, SLO = sh(CSV50), sh(CSVLO)
shift = lambda D, k: abs(float((S50 if D == 50000 else SLO)[(D, k)]["shift"]))

h19 = [r for r in rl if r["harm"] == 19]
h21 = [r for r in rl if r["harm"] == 21]
o19, o21 = h19[0], h21[0]
solve = [r for r in nk if r.get("event") == "solve" and r["tag"] == "h21 outer 0 target"][0]
solve19 = [r for r in nk if r.get("event") == "solve" and r["tag"] == "h19 outer 0 target"][0]
pcf21 = [r for r in nk if r.get("event") == "pc_formed" and r["tag"] == "h21 outer 0 target"]
taken = sum(1 for r in h21 if r.get("accepted"))
bad = []

carried = abs(o19["dDelta_full"])
dd = abs(o21["dDelta_full"]) if not MUT else 3.0e-25
s21 = shift(50000, 21) if not MUT else 3.0e-25
s19 = shift(50000, 19)
own = abs(o21["dDelta_full"] - o19["dDelta_full"])

print(f"consistency: nk target dDelta {solve['dDelta']:+.6e}, release_ls dDelta_full {o21['dDelta_full']:+.6e}, equal: "
      f"{solve['dDelta'] == o21['dDelta_full']}")
agree = abs(own - shift(50000, 21)) <= 1e-6 * own
print(f"consistency: dDelta_full(h21) - dDelta_full(h19) = {o21['dDelta_full'] - o19['dDelta_full']:+.6e} against the CSV's shift "
      f"{float(S50[(50000, 21)]['shift']):+.6e} (carried {o19['dDelta_full']:+.6e}), agree to 1e-6: {agree}")
if not MUT and not agree:
    bad.append("shift consistency")
print(f"records at h21: {len(h21)} (outer 0 only), steps taken {taken}, done {o21.get('done')}, released_by {o21.get('released_by')!r}; "
      f"h19 was released_by {o19.get('released_by')!r}")
print(f"harmonic step dh at outer 0: h19 {o19['dh']:.3e}, h21 {o21['dh']:.3e}")

print(f"\n|dDelta_full| {dd:.4e} = {dd / DDELTA:.3f} of --ddelta {DDELTA:.0e}: {'released' if dd <= DDELTA else 'above'}"
      f" (h19's untaken pending carried into it: {carried:.4e}, {carried / DDELTA:.3f} of --ddelta)")
r_dd = "released" if dd <= DDELTA else "above"
print(f"|s_21| {s21:.4e} = |dDelta_full(h21)| - carried: {s21 / DDELTA:.3e} of --ddelta, {s21 / carried:.3e} of the carried pending")

line = re.search(r"  h21: s_N .*", rule).group(0)
m = re.search(r"fall ([0-9.e+-]+); rho choices .*?rho_pre ([0-9.e+-]+); tail ([0-9.e+-]+) to ([0-9.e+-]+); pending ([-+0-9.e]+); "
              r"\(a\) (\w+).*?\(b\) (\w+).*?\(c\) (\w+)", line)
rho, tlo, thi, pend = float(m.group(2)), float(m.group(3)), float(m.group(4)), abs(float(m.group(5)))
fall = s21 / s19
a_now = "pass" if thi < BAR / 10 else "FAIL"
b_now = "pass" if fall <= rho else "FAIL"
c_now = "pass" if (max(pend, dd) if MUT else pend) + thi < DDELTA else "FAIL"
print(f"\nrules at h21 (the rule's own line: (a) {m.group(6)}, (b) {m.group(7)}, (c) {m.group(8)}):")
print(f"  (a) tail upper end {thi:.3e} against bar/10 {BAR / 10:.2e}: {thi / (BAR / 10):.3e} of it: {a_now}")
print(f"  (b) fall |s_21|/|s_19| {fall:.4e} against rho_pre {rho:.4e} (limit {rho * s19:.4e}): {fall / rho:.3e} of it: {b_now}")
print(f"  (c) |pending| {pend:.4e} + tail {thi:.3e} = {pend + thi:.4e} against --ddelta {DDELTA:.0e}: {(pend + thi) / DDELTA:.3f} of it: {c_now}")
if not MUT:
    for name, mine, theirs in (("(a)", a_now, m.group(6)), ("(b)", b_now, m.group(7)), ("(c)", c_now, m.group(8))):
        if mine != theirs:
            bad.append(f"{name} differs from stop_rule.py")
    print(f"  recomputed (a), (b), (c) equal stop_rule.py's: {not bad}")
tail = re.search(r"tail past h21.*", rule).group(0)
print(f"  {tail}")
print(f"  verdict of stop_rule.py: {[x for x in rule.strip().splitlines() if x.startswith(('stop after', 'continue'))][0]}; "
      f"{re.search(r'stages h23.*', rule).group(0)}")

print("\nfalls |s_k| / |s_previous harmonic| at D 50000 (h13 has no earlier stage):")
ks = (13, 15, 17, 19, 21)
val = {k: (s21 if (MUT and k == 21) else shift(50000, k)) for k in ks}
for i, k in enumerate(ks):
    print(f"  h{k}: |s| {val[k]:.4e}" + (f", fall {val[k] / val[ks[i - 1]]:.4e}" if i >= 1 else ""))
print("h19 at D 10000 / 20000 are floors; the shifts of h19, h21, h23 there (random signs):")
fl = {}
for D in (10000, 20000):
    v = [shift(D, k) for k in (19, 21, 23)]
    fl[D] = (min(v), max(v))
    print(f"  D {D}: h19 {v[0]:.4e}, h21 {v[1]:.4e}, h23 {v[2]:.4e}; fall h17->h19 {v[0] / shift(D, 17):.4e}")
print(f"  h21 at D 50000 {s21:.4e}: {s21 / fl[20000][1]:.3g} to {s21 / fl[20000][0]:.3g} times D 20000's range "
      f"({fl[20000][0]:.3e} to {fl[20000][1]:.3e}), {s21 / fl[10000][1]:.3g} to {s21 / fl[10000][0]:.3g} times D 10000's "
      f"({fl[10000][0]:.3e} to {fl[10000][1]:.3e})")
print(f"  h19 at D 50000 {s19:.4e} is {s19 / s21:.3g} times h21's own shift")

start = re.search(r"h21 outer 0 \(qq Jacobian\) starts (\d\d:\d\d:\d\d) UTC, predicted end (\d\d:\d\d) UTC \((\d+) s", log)
fmt = "%Y-%m-%d %H:%M:%S"
end = datetime.strptime(solve["utc"], fmt)
t0 = datetime.strptime("2026-12-03 " + start.group(1), fmt)
t1 = datetime.strptime("2026-12-04 " + start.group(2) + ":00", fmt)
secs = (end - t0).total_seconds()
own_s = int(re.search(r"h21 outer 0: target .*?\((\d+) s\)", log).group(1))
print(f"\nouter 0: started {start.group(1)} UTC, target solve ended {end:%H:%M:%S} UTC ({secs:.0f} s; the log's own figure {own_s} s)")
print(f"  {solve['products']} products in {solve['t_jvp']} s = {solve['t_jvp'] / solve['products']:.2f} s per product, "
      f"refreshed {solve['refreshed']}, preconditioner formed during it: {bool(pcf21)}; overhead {secs - solve['t_jvp']:.0f} s")
print(f"  h19 after its refresh: {solve19['products']} products in {solve19['t_jvp']} s = {solve19['t_jvp'] / solve19['products']:.2f} s per product "
      f"(h21's is {solve['t_jvp'] / solve['products'] / (solve19['t_jvp'] / solve19['products']) - 1:+.1%})")
print(f"  the run's printed 'predicted end {start.group(2)} UTC' ({start.group(3)} s, the last qq outer step): the stage ended "
      f"{(t1 - end).total_seconds() / 60:.0f} min before it, {secs / int(start.group(3)):.3f} of the printed duration")
print("  no h21 time was registered, so there is no band to score")
if MUT:
    ok = r_dd == "above" and b_now == "FAIL" and c_now == "FAIL"
    print(f"control --mutate: dDelta reading {r_dd}, (b) {b_now}, (c) {c_now}; expected above, FAIL, FAIL: {'fired' if ok else 'DID NOT FIRE'}")
    sys.exit(0 if ok else 1)
sys.exit(1 if bad else 0)
