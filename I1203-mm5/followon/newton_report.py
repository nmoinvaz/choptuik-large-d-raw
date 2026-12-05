#!/usr/bin/env python3
"""#1203 follow-on, the Newton test at D 3.05 M' 128: the change in lam against F_m, read from the run's records.

    python3 -I newton_report.py NEWTON_DIR STORED_BRACKET.jsonl [--plant=DLAM] [--mutate=badold|fprime|fmbar]

NEWTON_DIR holds newton.jsonl (newton_matched.py), det_new.jsonl (D_m of the new state at lam_b) and det_old.jsonl (D_m of the stored
state at lam_b, the determinism control), and states/*_matchednewton.npz. STORED_BRACKET.jsonl is the pilot's step3/root_m128.jsonl.

D_m is linear through its root: f(lam) = sign * exp(ln - ln_b) is -29 664 at lam_a = 6.125170139632504 and +1 at lam_b =
6.125170139637507 (the stored bracket's last two points), so f' = (1 - f_a) / (lam_b - lam_a) and the stored root is lam_b - 1/f'. On the
new state f_new(lam_b) gives the new root lam_b - f_new / f', and Delta lam = -(f_new - 1) / f'. The determinant of the new state is read on
the new state's own matched plan, so Delta lam includes the plan's change (955 matched steps against 986; #1078 found the root unmoved by
hmax 0.001 against 0.05 at D 3.044375).

Checks (each can fail): control B (det_old reproduces the stored sign and ln|det| at lam_b to 1e-9); the stored bracket has its one sign
change at lam_a, lam_b; the linear model stays inside the stored bracket's range (|f_new - 1| below |f_a| + 1, a root move below 5e-12); the pivot ratio of det_new is above 1e-20 (a determinant
that lost its gate is no measurement). Decision rule, written before the run (criteria_followon.md): F_m cut by 100x or more and
|Delta lam| below 1e-11: F_m at this size does not move the root; |Delta lam| above 1e-9: F_m matters; in between: the figure, no label.
Controls: --plant=DLAM moves det_new's (sign, ln) as if the root moved by DLAM, and the estimator must return DLAM to 1e-6 relative
(--mutate=fprime scales f' by 1.01 in the estimator only: that check must fail); --mutate=badold adds 1e-6 to det_old's ln: control B
must fail; --mutate=fmbar sets F_m after to 2e-27: the F_m bar check must fail. Exit 0 when every check holds, 1 otherwise."""
import json
import math
import os
import sys

args = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=", 1) if "=" in a else (a[2:], "1") for a in sys.argv[1:] if a.startswith("--"))
ND, BR = args[0], args[1]
mut = opt.get("mutate")
plant = float(opt["plant"]) if "plant" in opt else None
LA, LB = 6.125170139632504, 6.125170139637507
M_CHANGE_LAM = 6.125170139637507 - 6.125169893224386      # M' 96 to 128 at D 3.05 (pilot records)
bad = []


def check(name, ok, text):
    print(f"{'ok  ' if ok else 'FAIL'} {name}: {text}")
    if not ok:
        bad.append(name)


def rows(p):
    return [json.loads(x) for x in open(p) if x.strip()]


def det_at(rs, lam):
    c = [r for r in rs if r.get("kind") in ("det", "bracket_det") and r.get("which") == "m" and r["lam"] == lam]
    return c[-1] if c else None


st = rows(BR)
a, b = det_at(st, LA), det_at(st, LB)
check("stored bracket", a is not None and b is not None and a["sign"] == -1 and b["sign"] == 1,
      f"lam_a {LA!r} sign {a and a['sign']}, lam_b {LB!r} sign {b and b['sign']}")
fa = a["sign"] * math.exp(a["ln"] - b["ln"])
fprime = (1.0 - fa) / (LB - LA)
lam_old = LB - 1.0 / fprime
print(f"stored bracket: f(lam_a) {fa:.1f}, f' {fprime:.6e} per unit lam; the stored root lies 1/f' = {1.0 / fprime:.3e} below lam_b (below one double, {math.ulp(LB):.2e})")

nw = rows(os.path.join(ND, "newton.jsonl"))
v = next(r for r in nw if r["kind"] == "verdict")
fm0, fm1 = v["F_m_before"], (2e-27 if mut == "fmbar" else v["F_m_after"])
calls = [r for r in nw if r["kind"] == "call"]
check("F_m bar 1e-27 after", fm1 < 1e-27, f"F_m {fm0:.3e} -> {fm1:.3e}, a cut of {fm0 / fm1:.1f}x in {len(calls)} call(s): "
      + ", ".join(f"{c['F_before']:.2e}->{c['F_after']:.2e}" for c in calls))

old = det_at(rows(os.path.join(ND, "det_old.jsonl")), LB)
new = det_at(rows(os.path.join(ND, "det_new.jsonl")), LB)
if old is None or new is None:
    print(f"FAIL records: det_old {'present' if old else 'missing'}, det_new {'present' if new else 'missing'} (an unfinished determinant is not a measurement)")
    sys.exit(1)
ln_old = old["ln"] + (1e-6 if mut == "badold" else 0.0)
dln_ctl = ln_old - b["ln"]
check("control B: the stored state's D_m reproduced at lam_b", old["sign"] == b["sign"] and abs(dln_ctl) <= 1e-9,
      f"sign {old['sign']:+.0f} (stored {b['sign']:+.0f}), ln {old['ln']!r} (stored {b['ln']!r}), difference {dln_ctl:+.2e} (bar 1e-9); "
      f"pivot ratio {old['pmin'] / old['pmax']:.2e}")
if plant is not None:
    new = dict(old)                                      # a synthetic det_new: the stored state's pivots, the root moved by plant
ratio_new = new["pmin"] / new["pmax"]
check("pivot ratio of det_new", ratio_new > 1e-20, f"{ratio_new:.2e} (bar 1e-20)")

f_new = new["sign"] * math.exp(new["ln"] - b["ln"])
if plant is not None:
    f_new = 1.0 - plant * fprime                          # the root moved by plant, through the same linear model
fp_est = fprime * (1.01 if mut == "fprime" else 1.0)
dlam = -(f_new - 1.0) / fp_est
check("linear model valid", abs(f_new - 1.0) <= abs(fa) + 1.0,
      f"f_new(lam_b) {f_new!r} (the stored state's is 1), |f_new - 1| {abs(f_new - 1.0):.3e}; the stored bracket interpolates up to {abs(fa) + 1.0:.0f} (|Delta lam| {(abs(fa) + 1.0) / fprime:.1e})")
# resolution: control B is bit-exact (same matrix), so it bounds nothing for the new state's matrix; the new LU's own rounding does:
# dd carries about 1e-32 relative, so its smallest pivot is good to about 1e-32 / pivot ratio
res_rel = 1e-32 / ratio_new
print(f"resolution: the new determinant's pivot ratio {ratio_new:.2e} leaves its smallest pivot good to about {res_rel:.1e} relative, "
      f"a Delta lam of {res_rel / fprime:.1e}; the relative change of f seen is {abs(f_new - 1.0):.1e}")
if plant is not None:
    check("planted shift returned", abs(dlam - plant) <= 1e-6 * abs(plant), f"planted {plant:.3e}, returned {dlam:.6e}")

print(f"\nF_m {fm0:.3e} -> {fm1:.3e} (cut {fm0 / fm1:.1f}x); F_out {v['F_out_before']:.3e} -> {v['F_out_after']:.3e}; "
      f"calls' |dz| {', '.join('%.2e' % c['dz'] for c in calls)}; Delta of the state changes by {v['dDelta']:+.3e}")
print(f"D_m at lam_b on the new state: sign {new['sign']:+.0f}, ln {new['ln']!r} (stored {b['ln']!r}), f_new {f_new!r}")
print(f"Delta lam (new root - stored root) = {dlam:+.3e}; Delta gamma = {-dlam / lam_old ** 2:+.3e}; "
      f"against the M' 96 to 128 change of lam {M_CHANGE_LAM:+.3e}: {abs(dlam) / M_CHANGE_LAM:.2e} of it")
cut = fm0 / fm1
if abs(dlam) > 1e-9:
    label = "F_m matters: every F_m above the bar is a flag on its root"
elif cut >= 100 and abs(dlam) < 1e-11:
    label = "F_m at this size does not move the root"
else:
    label = (f"in between by the written rule: no label (cut {cut:.1f}x, below the rule's 100x; the last call cut F_m by "
             f"{calls[-1]['F_before'] / calls[-1]['F_after']:.1f}x, below the floor rule's 10x, at {fm1:.1e}; |Delta lam| {abs(dlam):.2e} is {'below' if abs(dlam) < 1e-11 else 'above'} 1e-11)")
print(f"decision rule: {label}")
print(f"newton_report{(' --plant=' + str(plant)) if plant is not None else ''}{(' --mutate=' + mut) if mut else ''}: {'PASS' if not bad else 'FAIL'}")
sys.exit(1 if bad else 0)
