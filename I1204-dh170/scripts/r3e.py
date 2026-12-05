"""R3' cause, experiment r3e (r3_cause.md, Amendment 1): sup R change of the valley reading when the valley's start node x = 0.01 is multiplied by
1 + delta s(theta), delta from one ulp to 1e-8, on the five states of r3c's failing rows. E1 to E4 as the amendment defines them; exit 0 iff all hold at
all five failing rows (E1 at every covered row). Writes r3e.json and r3e.log."""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402

import files3 as F3  # noqa: E402
import lib1204 as L  # noqa: E402
import tilt1204 as T  # noqa: E402

log, fails = [], []
ULP = 2.220446049250313e-16
DELTAS = [("ulp", ULP), ("1e-13", 1e-13), ("1e-11", 1e-11), ("1e-10", 1e-10), ("1e-9", 1e-9), ("1e-8", 1e-8)]
FAILING = {(3.0425, 320, "e"), (3.040, 320, "e"), (3.033, 384, "e"), (3.031, 320, "absp"), (3.031, 320, "e")}


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    log.append(s)


def check(cond, msg):
    say(("ok   " if cond else "FAIL ") + msg)
    if not cond:
        fails.append(msg)


def pulse(r):
    return L.Pulse(r["D"], r["M"], r["p"], r["m"], r["a"])


def dsup(P0, m0, P1, name):
    xa, ta, lo, hi, em = L.window(m0, "fwhm")
    if not (lo <= -0.5 and hi >= 0.5 and em >= 0.5 and hi > lo and not m0["open"]):
        return None
    xi, eta = np.linspace(lo, hi, 41), np.linspace(-em, em, 41)
    d = L.profile(P1, name, m0, xa, ta, xi, eta, "R") - L.profile(P0, name, m0, xa, ta, xi, eta, "R")
    return float(np.abs(d).max())


def pert(delta):
    return lambda th: 1.0 + delta * np.where(np.sin(37.0 * th + 1.0) >= 0, 1.0, -1.0)


# d_11 of every covered row of r3c_run1.out, for the failing rows' rule E4 and the descriptive ratio
D11 = {}
for line in open("r3c_run1.out"):
    m = re.match(r"D (\S+) M (\d+) (\S+)\s+d_9,10,11 \['([^']+)', '([^']+)', '([^']+)'\]", line)
    if m:
        D11[(round(float(m.group(1)), 4), int(m.group(2)), m.group(3))] = float(m.group(6))
for k in FAILING:
    assert k in D11, k

rows = []
for D, f in [(3.0425, F3.PLAN_PAIRS[0][1]), (3.0425, F3.PLAN_PAIRS[1][1]), (3.040, F3.PLAN_PAIRS[2][1]), F3.HX_ADDED[-1], F3.LX_ADDED[-1]]:
    P0 = pulse(T.sample_tilted(f))
    M = P0.M
    runs = {k: pulse(T.sample_tilted(f, corrupt=(0.01, pert(v)))) for k, v in DELTAS}
    for name in L.FIELDS:
        m0 = L.measure(P0, name)
        d = {k: dsup(P0, m0, P, name) for k, P in runs.items()}
        say("D %.5f M %d %-5s d_n: %s" % (D, M, name, "  ".join("%s %s" % (k, "%.2e" % v if v is not None else "-") for k, v in d.items())))
        rows.append(dict(D=D, M=M, field=name, **d))
        if None in d.values():
            say("     reading not valid: not tested")
            continue
        key = (round(D, 4), M, name)
        if d["ulp"] > 1e-15:
            check(d["1e-8"] >= 100 * d["ulp"], "E1 D %.5f M %d %s: d_n(1e-8) %.2e >= 100 d_n(ulp) %.2e" % (D, M, name, d["1e-8"], 100 * d["ulp"]))
        if key in D11:
            say("     d_11 %.2e, d_11 / d_n(ulp) = %.2f (descriptive)" % (D11[key], D11[key] / d["ulp"] if d["ulp"] > 0 else float("nan")))
        if key in FAILING:
            check(1 / 3 <= d["1e-13"] / d["ulp"] <= 3, "E2 %s: d_n(1e-13)/d_n(ulp) = %.2f in [1/3, 3]" % (key, d["1e-13"] / d["ulp"]))
            check(3 <= d["1e-8"] / d["1e-9"] <= 30, "E3 %s: d_n(1e-8)/d_n(1e-9) = %.2f in [3, 30]" % (key, d["1e-8"] / d["1e-9"]))
            check(D11[key] / 10 <= d["ulp"] <= 10 * D11[key], "E4 %s: d_11/10 = %.2e <= d_n(ulp) = %.2e <= 10 d_11 = %.2e" % (key, D11[key] / 10, d["ulp"], 10 * D11[key]))
    json.dump(dict(rows=rows, fails=fails), open("r3e.json", "w"), indent=1)
tested = {(round(r["D"], 4), r["M"], r["field"]) for r in rows if None not in [r[k] for k, _ in DELTAS]}
if not FAILING <= tested:
    check(False, "all five failing rows were tested (%d)" % len(FAILING & tested))
verdict = "the reader is at its floor: E1 to E4 hold" if not fails else "cause not found: %d of E1 to E4 failed" % len(fails)
say("VERDICT:", verdict)
json.dump(dict(rows=rows, fails=fails, verdict=verdict), open("r3e.json", "w"), indent=1)
open("r3e.log", "w").write("\n".join(log) + "\n")
sys.exit(1 if fails else 0)
