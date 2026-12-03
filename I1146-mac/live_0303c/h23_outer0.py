#!/usr/bin/env python3
"""D 50000's h23 outer 0 (#1146): outcome, dDelta and shift, the three rules of stop_rule.py evaluated at h23, h23 against h21 and the
floors of D 10000 and D 20000, the time.
No h23 band or prediction was registered. The readings are numbers against stated bounds: the stop rule's (a), (b), (c) at h23 and the
tail estimate that stop_rule.py printed after h21 (live_0303b/run_0303b/stop_rule_D50000.log). stop_rule.py returns at the first
passing stage (h21), so it prints no h23 line: `line()` below repeats evaluate()'s formulas (stop_rule.lsq_ratio and tail are imported)
and is checked first against stop_rule.py's own printed lines for h17, h19 and h21.
Usage: h23_outer0.py nk.jsonl release_ls.jsonl rls.log far_shifts_D50000_0303c.csv far_shifts.csv stop_rule_D50000.log
                     stop_rule_D50000_after_h21.log [--mutate]
Exit 1 when `line()` disagrees with stop_rule.py's printed lines (normal run).
--mutate runs two controls and exits 0 when both fire: (1) |s_21| x 100 in `line()` must disagree with stop_rule.py's h21 line;
(2) s_23 replaced by 1e-31 (below h21's) must turn (b) at h23 into pass and the reading 'above h21' into 'below h21'."""
import csv
import json
import math
import os
import re
import sys
from datetime import datetime

NK, RL, LOG, CSV50, CSVLO, RULE, RULE21 = sys.argv[1:8]
MUT = "--mutate" in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "run_0303c"))
from stop_rule import lsq_ratio, tail  # noqa: E402

DDELTA = 1e-25
BAR = 2.1e-25
N0 = 15

nk = [json.loads(x) for x in open(NK) if x.strip()]
rl = [json.loads(x.replace("NaN", "null")) for x in open(RL) if x.strip()]
log = open(LOG).read()
rule = open(RULE).read()
rule21 = open(RULE21).read()


def completed(path, D):
    return {int(r["harm"]): dict(s=float(r["shift"]), p=float(r["pending"]), outcome=r["outcome"])
            for r in csv.DictReader(open(path)) if r["M"] == "48" and int(r["D"]) == D and r["outcome"] in ("released", "floor")}


ST = completed(CSV50, 50000)
REFS = {10000: completed(CSVLO, 10000), 20000: completed(CSVLO, 20000)}
f3 = lambda v: "none" if v is None else f"{v:.3e}"  # noqa: E731


def line(st, N):
    """The text of stop_rule.evaluate()'s line for completed stage N (same formulas), with a, b, c."""
    ch = {"own": lsq_ratio(st, N0, N)}
    pre = {"own": lsq_ratio(st, N0, N - 2)}
    for D, rs in REFS.items():
        ch[f"D{D}"] = lsq_ratio(rs, N0, N)
        pre[f"D{D}"] = lsq_ratio(rs, N0, N)
    vals = [v for v in ch.values() if v is not None]
    pvals = [v for v in pre.values() if v is not None]
    rho_hi, rho_lo, rho_pre = max(vals), min(vals), max(pvals)
    sN, sP, pN = st[N]["s"], st[N - 2]["s"], st[N]["p"]
    fall = abs(sN / sP)
    T_hi, T_lo = tail(sN, rho_hi), tail(sN, rho_lo)
    a, b, c = T_hi < BAR / 10, fall <= rho_pre * (1 + 1e-9), abs(pN) + T_hi < DDELTA
    txt = (f"  h{N}: s_N {sN:+.3e}, s_N-2 {sP:+.3e}, fall {fall:.3e}; rho choices "
           + ", ".join(f"{k} {f3(v)}" for k, v in ch.items())
           + f"; rho_pre {f3(rho_pre)}; tail {T_lo:.2e} to {T_hi:.2e}; pending {pN:+.2e}; "
           + f"(a) {'pass' if a else 'FAIL'} (bar/10 {BAR / 10:.1e}), (b) {'pass' if b else 'FAIL'}, "
           + f"(c) {'pass' if c else 'FAIL'} (ddelta {DDELTA:.0e})")
    return txt, dict(a=a, b=b, c=c, fall=fall, rho_pre=rho_pre, rho_hi=rho_hi, T_hi=T_hi, T_lo=T_lo, pN=pN, sN=sN, sP=sP)


bad = []
# check 1: line() equals stop_rule.py's printed lines at h17, h19, h21
printed = {int(m.group(1)): m.group(0) for m in re.finditer(r"^  h(\d+): s_N .*$", rule, re.M)}
print("line() against stop_rule.py's printed lines (equal as text):")
for N in (17, 19, 21):
    st = dict(ST)
    if MUT and N == 21:
        st[21] = dict(st[21], s=st[21]["s"] * 100)
    mine, _ = line(st, N)
    eq = mine == printed[N]
    print(f"  h{N}: {eq}")
    if not MUT and not eq:
        bad.append(f"line() differs from stop_rule.py at h{N}")
if MUT:
    st = dict(ST)
    st[21] = dict(st[21], s=st[21]["s"] * 100)
    c1 = line(st, 21)[0] != printed[21]
    print(f"control (1): |s_21| x 100 disagrees with stop_rule.py's h21 line: {'fired' if c1 else 'DID NOT FIRE'}")

h21 = [r for r in rl if r["harm"] == 21]
h23 = [r for r in rl if r["harm"] == 23]
o21, o23 = h21[0], h23[0]
solve = [r for r in nk if r.get("event") == "solve" and r["tag"] == "h23 outer 0 target"][0]
solve21 = [r for r in nk if r.get("event") == "solve" and r["tag"] == "h21 outer 0 target"][0]
pcf23 = [r for r in nk if r.get("event") == "pc_formed" and r["tag"] == "h23 outer 0 target"]
taken = sum(1 for r in h23 if r.get("accepted"))

carried = abs(o21["dDelta_full"])
dd = abs(o23["dDelta_full"])
s23, s21 = abs(ST[23]["s"]), abs(ST[21]["s"])
s19 = abs(ST[19]["s"])
if MUT:
    s23 = 1e-31
print(f"\nconsistency: nk target dDelta {solve['dDelta']:+.6e}, release_ls dDelta_full {o23['dDelta_full']:+.6e}, equal: "
      f"{solve['dDelta'] == o23['dDelta_full']}")
own = abs(o23["dDelta_full"] - o21["dDelta_full"])
agree = abs(own - s23) <= 1e-6 * own if not MUT else True
print(f"consistency: dDelta_full(h23) - dDelta_full(h21) = {o23['dDelta_full'] - o21['dDelta_full']:+.6e} against the CSV's shift "
      f"{ST[23]['s']:+.6e} (carried {o21['dDelta_full']:+.6e}), agree to 1e-6: {agree}")
if not agree:
    bad.append("shift consistency")
print(f"records at h23: {len(h23)} (outer 0 only), steps taken {taken}, done {o23.get('done')}, released_by {o23.get('released_by')!r}; "
      f"h21 was released_by {o21.get('released_by')!r}")
print(f"harmonic step dh at outer 0: h21 {o21['dh']:.3e}, h23 {o23['dh']:.3e}")
print(f"\n|dDelta_full| {dd:.4e} = {dd / DDELTA:.3f} of --ddelta {DDELTA:.0e}: {'released' if dd <= DDELTA else 'above'}"
      f" (the untaken pending carried into it from h21: {carried:.4e}, {carried / DDELTA:.3f} of --ddelta)")
print(f"|s_23| {s23:.4e} = |dDelta_full(h23)| - carried: {s23 / DDELTA:.3e} of --ddelta, {s23 / BAR:.3e} of the bar {BAR:.1e}, "
      f"{s23 / carried:.3e} of the carried pending")

# rules at h23
st23 = dict(ST)
if MUT:
    st23[23] = dict(st23[23], s=math.copysign(1e-31, st23[23]["s"]))
txt23, r23 = line(st23, 23)
print("\nrules at h23 (line() on the stop rule's own formulas; stop_rule.py returns at h21 and prints no h23 line):")
print(txt23)
print(f"  (a) tail upper end {r23['T_hi']:.3e} against bar/10 {BAR / 10:.2e}: {r23['T_hi'] / (BAR / 10):.3e} of it: "
      f"{'pass' if r23['a'] else 'FAIL'}")
print(f"  (b) fall |s_23|/|s_21| {r23['fall']:.4e} against rho_pre {r23['rho_pre']:.4e}: {r23['fall'] / r23['rho_pre']:.3g} of it: "
      f"{'pass' if r23['b'] else 'FAIL'}")
print(f"  (c) |pending| {abs(r23['pN']):.4e} + tail {r23['T_hi']:.3e} = {abs(r23['pN']) + r23['T_hi']:.4e} against --ddelta "
      f"{DDELTA:.0e}: {(abs(r23['pN']) + r23['T_hi']) / DDELTA:.3f} of it: {'pass' if r23['c'] else 'FAIL'}")
print(f"  verdict of stop_rule.py (all stages through h23 in): {[x for x in rule.strip().splitlines() if x.startswith(('stop after', 'continue'))][0]}; "
      f"{re.search(r'stages h23.*', rule).group(0)}")

# the h21 tail estimate against h23's measured shift
t21 = re.search(r"tail past h21 \(the last completed stage\): ([0-9.e+-]+) to ([0-9.e+-]+) ", rule21)
lo, hi = float(t21.group(1)), float(t21.group(2))
print(f"\nthe tail estimate printed after h21 (past h23): {lo:.3e} to {hi:.3e} (the sum of every later stage, fit choices)")
print(f"  |s_23| measured {s23:.4e} = {s23 / hi:.4g} to {s23 / lo:.4g} times that estimate: "
      f"{'inside' if lo <= s23 <= hi else 'above' if s23 > hi else 'below'} it")
print(f"  |s_23| / |s_21| = {s23 / s21:.4f}: h23 is {'above' if s23 > s21 else 'below'} h21's shift; "
      f"signs s_21 {ST[21]['s']:+.3e}, s_23 {ST[23]['s']:+.3e}")
print(f"  stopping after h21 leaves pending {ST[21]['p']:+.4e} where h23 leaves {ST[23]['p']:+.4e}: difference "
      f"{ST[23]['p'] - ST[21]['p']:+.3e} = {abs(ST[23]['p'] - ST[21]['p']) / DDELTA:.3e} of --ddelta, {abs(ST[23]['p'] - ST[21]['p']) / BAR:.3e} of the bar")

print("\nfalls |s_k| / |s_previous harmonic| at D 50000 (h13 has no earlier stage):")
ks = (13, 15, 17, 19, 21, 23)
val = {k: (s23 if (MUT and k == 23) else abs(ST[k]["s"])) for k in ks}
for i, k in enumerate(ks):
    print(f"  h{k}: |s| {val[k]:.4e}" + (f", fall {val[k] / val[ks[i - 1]]:.4e}" if i >= 1 else ""))
fl = {}
print("the shifts of h19, h21, h23 at the lower D (random signs; the largest is an upper bound on the floor):")
for D in (10000, 20000):
    v = [REFS[D][k]["s"] for k in (19, 21, 23)]
    fl[D] = (min(abs(x) for x in v), max(abs(x) for x in v))
    print(f"  D {D}: h19 {v[0]:+.4e}, h21 {v[1]:+.4e}, h23 {v[2]:+.4e}")
print(f"  h23 at D 50000 {s23:.4e}: {s23 / fl[20000][1]:.3g} to {s23 / fl[20000][0]:.3g} times D 20000's range "
      f"({fl[20000][0]:.3e} to {fl[20000][1]:.3e}), {s23 / fl[10000][1]:.3g} to {s23 / fl[10000][0]:.3g} times D 10000's "
      f"({fl[10000][0]:.3e} to {fl[10000][1]:.3e})")
print(f"  h21 at D 50000 {s21:.4e}: {s21 / fl[20000][1]:.3g} to {s21 / fl[20000][0]:.3g} times D 20000's range")
print(f"  at D 20000 the three stages' |s| span a factor {fl[20000][1] / fl[20000][0]:.3g}; at D 50000 h21 and h23 differ by {s23 / s21:.3g}")
print(f"  h19 at D 50000 {s19:.4e} is {s19 / s23:.3g} times h23's own shift")

start = re.search(r"h23 outer 0 \(qq Jacobian\) starts (\d\d:\d\d:\d\d) UTC, predicted end (\d\d:\d\d) UTC \((\d+) s", log)
fmt = "%Y-%m-%d %H:%M:%S"
end = datetime.strptime(solve["utc"], fmt)
t0 = datetime.strptime("2026-12-03 " + start.group(1), fmt)
t1 = datetime.strptime("2026-12-04 " + start.group(2) + ":00", fmt)
secs = (end - t0).total_seconds()
own_s = int(re.search(r"h23 outer 0: target .*?\((\d+) s\)", log).group(1))
pp = lambda r: r["t_jvp"] / r["products"]  # noqa: E731
print(f"\nouter 0: started {start.group(1)} UTC, target solve ended {end:%H:%M:%S} UTC ({secs:.0f} s; the log's own figure {own_s} s)")
print(f"  {solve['products']} products in {solve['t_jvp']} s = {pp(solve):.2f} s per product, refreshed {solve['refreshed']}, "
      f"central difference {solve.get('central')}, preconditioner formed during it: {bool(pcf23)}; overhead {secs - solve['t_jvp']:.0f} s")
print(f"  h21: {solve21['products']} products in {solve21['t_jvp']} s = {pp(solve21):.2f} s per product (h23's is {pp(solve) / pp(solve21) - 1:+.1%}), "
      f"central difference {solve21.get('central')}; products h23/h21 {solve['products'] / solve21['products']:.2f}")
print(f"  residual res {solve['res']:.3e} (h21 {solve21['res']:.3e}), eta {solve['eta']:.0e}, target |F| {solve['F']:.3e} (h21 {solve21['F']:.3e})")
print(f"  the run's printed 'predicted end {start.group(2)} UTC' ({start.group(3)} s, the last qq outer step): the stage ended "
      f"{(t1 - end).total_seconds() / 60:.0f} min before it, {secs / int(start.group(3)):.3f} of the printed duration")
print("  no h23 time was registered, so there is no band to score")
if MUT:
    ok2 = r23["b"] and (s23 < s21)
    print(f"control (2): s_23 = 1e-31: (b) at h23 {'pass' if r23['b'] else 'FAIL'}, reading {'below' if s23 < s21 else 'above'} h21; "
          f"expected pass, below: {'fired' if ok2 else 'DID NOT FIRE'}")
    ok = c1 and ok2
    print(f"control --mutate: {'both fired' if ok else 'DID NOT FIRE'}")
    sys.exit(0 if ok else 1)
sys.exit(1 if bad else 0)
