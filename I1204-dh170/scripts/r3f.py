"""R3' cause, experiment r3f (r3_cause.md, Amendment 2): F(tol) = sup R change of the valley reading when the start node x = 0.01 is multiplied by
1 + ulp s(theta), both readings at the valley tolerance tol, on the five states of r3c's failing rows. T1 to T3 as the amendment defines them; exit 0 iff
T1 holds and T2 or T3 holds. Writes r3f.json and r3f.log."""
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
TOLS = [("1e-11", (1e-11, 1e-13)), ("1e-12", (1e-12, 1e-14)), ("1e-13", (1e-13, 1e-15)), ("3e-14", (3e-14, 1e-16))]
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


R3E = {}
for r in json.load(open("r3e_run1.json"))["rows"]:
    R3E[(round(r["D"], 4), r["M"], r["field"])] = r["ulp"]

rows = []
for D, f in [(3.0425, F3.PLAN_PAIRS[0][1]), (3.0425, F3.PLAN_PAIRS[1][1]), (3.040, F3.PLAN_PAIRS[2][1]), F3.HX_ADDED[-1], F3.LX_ADDED[-1]]:
    pairs = {}
    for k, tol in TOLS:
        pairs[k] = (pulse(T.sample_tilted(f, vtol=tol)), pulse(T.sample_tilted(f, corrupt=(0.01, pert(ULP)), vtol=tol)))
    M = pairs["1e-12"][0].M
    for name in L.FIELDS:
        F = {}
        for k, (P0, P1) in pairs.items():
            F[k] = dsup(P0, L.measure(P0, name), P1, name)
        say("D %.5f M %d %-5s F(tol): %s" % (D, M, name, "  ".join("%s %s" % (k, "%.2e" % v if v is not None else "-") for k, v in F.items())))
        rows.append(dict(D=D, M=M, field=name, **F))
    json.dump(dict(rows=rows, fails=fails), open("r3f.json", "w"), indent=1)
by = {(round(r["D"], 4), r["M"], r["field"]): r for r in rows}
t2, t3 = [], []
for key in sorted(FAILING):
    r = by[key]
    check(abs(r["1e-12"] / R3E[key] - 1) <= 0.01, "T1 %s: F(1e-12) %.3e vs r3e d_n(ulp) %.3e within 1%%" % (key, r["1e-12"], R3E[key]))
    q = r["3e-14"] / r["1e-12"]
    say("     %s: F(3e-14)/F(1e-12) = %.3f; F(1e-11)/F(1e-12) = %.2f; F(1e-13)/F(1e-12) = %.2f" % (key, q, r["1e-11"] / r["1e-12"], r["1e-13"] / r["1e-12"]))
    t2.append(q <= 0.1)
    t3.append(1 / 3 <= q <= 3)
T2, T3 = all(t2), all(t3)
say("T2 (the floor follows the tolerance): %s (%d of 5 rows)" % ("holds" if T2 else "does not hold", sum(t2)))
say("T3 (the floor does not follow the tolerance): %s (%d of 5 rows)" % ("holds" if T3 else "does not hold", sum(t3)))
verdict = "T1 failed: the reading is not reproducible, nothing is concluded" if fails else "the floor follows the tolerance (T2)" if T2 else "the floor does not follow the tolerance (T3)" if T3 else "undecided: neither T2 nor T3 at all five rows"
say("VERDICT:", verdict)
json.dump(dict(rows=rows, fails=fails, T2=T2, T3=T3, verdict=verdict), open("r3f.json", "w"), indent=1)
open("r3f.log", "w").write("\n".join(log) + "\n")
sys.exit(1 if fails or not (T2 or T3) else 0)
