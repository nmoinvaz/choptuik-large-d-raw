#!/usr/bin/env python3
"""D 50000's h19 outer 0 against the pre-registration of comment 7370528493 (#1146): its dDelta and shift, rule (b), the outcome and the end time.
Usage: h19_outer0.py nk.jsonl release_ls.jsonl rls.log far_shifts_D50000_0303.csv h19_prediction.out stop_rule_D50000.log [--mutate]
--mutate replaces the measured dDelta_full and shift by 1.0e-29, inside the registered band; every verdict must then be OK or pass,
and the run exits 1 when one is not (the control that the verdicts below can flip)."""
import csv
import json
import math
import re
import sys
from datetime import datetime, timedelta

NK, RL, LOG, CSV, PRED, RULE = sys.argv[1:7]
MUT = "--mutate" in sys.argv
BAND = (1.23e-30, 2.72e-29)  # registered |s_19| (comment 7370528493)
DDELTA = 1e-25


def verdict(v, lo, hi):
    """OK inside the band, WATCH within 10x of its ends, BAD beyond"""
    if lo <= v <= hi:
        return "OK"
    return "WATCH" if lo / 10 <= v <= hi * 10 else "BAD"


nk = [json.loads(x) for x in open(NK) if x.strip()]
rl = [json.loads(x.replace("NaN", "null")) for x in open(RL) if x.strip()]
log = open(LOG).read()
pred = open(PRED).read()
rule = open(RULE).read()
h19 = [r for r in rl if r["harm"] == 19]
o0 = h19[0]
solve = [r for r in nk if r.get("event") == "solve" and r["tag"] == "h19 outer 0 target"][0]
pcf = [r for r in nk if r.get("event") == "pc_formed" and r["tag"] == "h19 outer 0 target"]
row = [r for r in csv.DictReader(open(CSV)) if r["M"] == "48" and r["harm"] == "19"][0]

dd = abs(o0["dDelta_full"]) if not MUT else 1.0e-29
s19 = abs(float(row["shift"])) if not MUT else 1.0e-29
s17 = abs(float([r for r in csv.DictReader(open(CSV)) if r["M"] == "48" and r["harm"] == "17"][0]["shift"]))
taken = sum(1 for r in h19 if r.get("accepted"))
bad = []

print(f"consistency: nk target dDelta {solve['dDelta']:+.6e}, release_ls dDelta_full {o0['dDelta_full']:+.6e}, equal: "
      f"{solve['dDelta'] == o0['dDelta_full']}")
print(f"records at h19: {len(h19)} (outer 0 only), steps taken {taken}, done {o0.get('done')}, released_by {o0.get('released_by')!r}")
ok = bool(o0.get("done")) and taken == 0 and len(h19) == 1
print(f"outcome registered: released at outer 0 with no step: {'OK' if ok else 'NOT AS PREDICTED'}")
bad += [] if ok else ["outcome"]

v1 = verdict(dd, *BAND)
print(f"\n|dDelta_full| {dd:.4e}; registered at most {BAND[1]:.2e} (band {BAND[0]:.2e} to {BAND[1]:.2e}): {dd / BAND[1]:.3g}x the band's top, {v1}")
print(f"  against --ddelta {DDELTA:.0e}: {dd / DDELTA:.3f} of the bar, {'released' if dd <= DDELTA else 'above'}; the pending {row['pending']} is left untaken "
      f"(delta_before == delta_after: {row['delta_before'] == row['delta_after']})")
v2 = verdict(s19, *BAND)
print(f"|s_19| {s19:.4e} against the band: {math.log10(s19 / BAND[1]):.2f} decades above its top, {v2}")
bad += [] if v1 == "OK" else ["dDelta band"]
bad += [] if v2 == "OK" else ["shift band"]

lim = float(re.search(r"rule \(b\) limit at h19 = rho_pre \|s_17\| = ([0-9.e+-]+)", pred).group(1))
rho_pre_reg = float(re.search(r"rho_pre ([0-9.e+-]+); rule", pred).group(1))
fall = s19 / s17
m = re.search(r"h19: s_N .*?rho_pre ([0-9.e+-]+); tail ([0-9.e+-]+) to ([0-9.e+-]+); pending ([-+0-9.e]+); \(a\) (\w+).*?\(b\) (\w+).*?\(c\) (\w+)", rule)
rho_now = float(m.group(1))
b_reg = "pass" if s19 <= lim else "FAIL"
b_now = "pass" if fall <= rho_now else "FAIL"
print(f"\nrule (b) at h19: fall |s_19|/|s_17| = {fall:.4f}")
print(f"  registered limit {lim:.4e} (rho_pre {rho_pre_reg:.4e}): |s_19| is {s19 / lim:.4g}x it: {b_reg}")
print(f"  stop_rule.py on the live data: rho_pre {rho_now:.4e} (limit {rho_now * s17:.4e}): {fall / rho_now:.3g}x it: {b_now} (its own line: (a) {m.group(5)}, (b) {m.group(6)}, (c) {m.group(7)})")
print(f"  tail past h19 {m.group(2)} to {m.group(3)}, pending {m.group(4)}")
print(f"  verdict of stop_rule.py: {rule.strip().splitlines()[-1]}")
bad += [] if b_reg == "pass" else ["rule (b) registered"]

DAY = "2026-12-03 "
at = lambda hms: datetime.strptime(DAY + hms, "%Y-%m-%d %H:%M:%S" if hms.count(":") == 2 else "%Y-%m-%d %H:%M")
mins = lambda a, b: (a - b).total_seconds() / 60
start = re.search(r"h19 outer 0 \(qq Jacobian\) starts (\d\d:\d\d:\d\d) UTC, predicted end (\d\d:\d\d) UTC \((\d+) s", log)
end = datetime.strptime(solve["utc"], "%Y-%m-%d %H:%M:%S")
pc = pcf[0] if pcf else None
secs = (end - at(start.group(1))).total_seconds()
print(f"\nouter 0: started {start.group(1)} UTC, target solve ended {end:%H:%M:%S} UTC ({secs:.0f} s; the log's own line "
      f"{re.search(r'h19 outer 0: target .*?\((\d+) s\)', log).group(1)} s)")
if pc:
    pct = datetime.strptime(pc["utc"], "%Y-%m-%d %H:%M:%S")
    print(f"  preconditioner formed at {pct:%H:%M:%S} UTC ({pc['why']}, Jacobian {pc['t_jac']} s), so the old one served until "
          f"{(pct - timedelta(seconds=pc['t_jac'])):%H:%M:%S} UTC; {solve['products']} products after it, {solve['t_jvp']} s")
nr = re.search(r"no preconditioner rebuild.*?ends (\d\d:\d\d) UTC to (\d\d:\d\d) UTC", pred, re.S)
rb = re.search(r"with a rebuild.*?ends (\d\d:\d\d) UTC", pred)
print("end time against each prediction (positive = the stage ended later):")
print(f"  no-rebuild band {nr.group(1)} to {nr.group(2)} UTC (mine, registered 07:01): {mins(end, at(nr.group(2))):+.0f} min from the band's late end")
print(f"  rebuild case {rb.group(1)} UTC (mine, registered 07:01): {mins(end, at(rb.group(1))):+.0f} min")
print(f"  the run's printed 'predicted end {start.group(2)} UTC' ({start.group(3)} s, the last qq outer step): {mins(end, at(start.group(2))):+.0f} min")

dh0 = {r["harm"]: r["dh"] for r in rl if r["outer"] == 0}
print("\nharmonic step size dh at outer 0 of each stage:", ", ".join(f"h{k} {v:.3e}" for k, v in sorted(dh0.items())))
if MUT:
    print(f"control --mutate: verdicts {v1}, {v2}, (b) {b_reg}; expected OK, OK, pass: {'fired' if not bad else 'DID NOT FIRE'}")
    sys.exit(1 if bad else 0)
