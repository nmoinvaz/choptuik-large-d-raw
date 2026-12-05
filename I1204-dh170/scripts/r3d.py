"""R3' cause (r3_cause.md): sup R change of the valley reading when the valley's start node x = 0.01 is perturbed by 1 + delta s(theta) (one ulp, and 1e-13), and when the node x = 0.02 is perturbed (control).
Exit 0 iff controls (a), (b) and linearity hold and the verdict is as r3_cause.md defines it; the verdict itself is printed. Writes r3d.json and r3d.log."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402

import files3 as F3  # noqa: E402
import lib1204 as L  # noqa: E402
import tilt1204 as T  # noqa: E402

log, fails = [], []
ULP = 2.220446049250313e-16
D11 = {  # d_11 of scripts/r3c_run1.out at the failing rows: (D, M, field)
    (3.0425, 320, "e"): 4.08e-9, (3.040, 320, "e"): 7.70e-9, (3.033, 384, "e"): 2.85e-9, (3.031, 320, "absp"): 5.31e-9, (3.031, 320, "e"): 7.24e-9}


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


rows, support = [], {}
for D, f in [(3.0425, F3.PLAN_PAIRS[0][1]), (3.0425, F3.PLAN_PAIRS[1][1]), (3.040, F3.PLAN_PAIRS[2][1]), F3.HX_ADDED[-1], F3.LX_ADDED[-1]]:
    P0 = pulse(T.sample_tilted(f))
    M = P0.M
    runs = {"ulp": pulse(T.sample_tilted(f, corrupt=(0.01, pert(ULP)))), "1e-13": pulse(T.sample_tilted(f, corrupt=(0.01, pert(1e-13)))),
            "node02": pulse(T.sample_tilted(f, corrupt=(0.02, pert(1e-13))))}
    for name in L.FIELDS:
        m0 = L.measure(P0, name)
        d = {k: dsup(P0, m0, P, name) for k, P in runs.items()}
        say("D %.5f M %d %-5s d_n: ulp %s  1e-13 %s  node 0.02 %s" % (D, M, name, *["%.2e" % d[k] if d[k] is not None else "-" for k in ("ulp", "1e-13", "node02")]))
        row = dict(D=D, M=M, field=name, **{k: v for k, v in d.items()})
        rows.append(row)
        if None in d.values():
            say("     reading not valid: not tested")
            continue
        check(d["1e-13"] > 1e-9, "control (a) D %.5f M %d %s: perturbation at 1e-13 seen (%.2e > 1e-9)" % (D, M, name, d["1e-13"]))
        check(d["node02"] <= 1e-15, "control (b) D %.5f M %d %s: perturbation at node 0.02 not seen by the valley (%.2e <= 1e-15)" % (D, M, name, d["node02"]))
        if d["ulp"] > 1e-15:
            r = d["1e-13"] / d["ulp"]
            check(140 <= r <= 1400, "linearity D %.5f M %d %s: d_n(1e-13)/d_n(ulp) = %.0f in [140, 1400]" % (D, M, name, r))
        key = (D, M, name)
        if key in D11:
            ok = D11[key] / 10 <= d["ulp"] <= 10 * D11[key]
            support[key] = ok
            say("     failing row %s: d_11 %.2e, d_n(ulp) %.2e, ratio %.2f: H_floor %s; K = d_n/delta = %.2e" % (key, D11[key], d["ulp"], d["ulp"] / D11[key], "supported" if ok else "REJECTED", d["ulp"] / ULP))
if len(support) != 5:
    check(False, "all five failing rows were tested (%d)" % len(support))
verdict = "H_floor SUPPORTED at all five failing rows" if len(support) == 5 and all(support.values()) else "H_floor REJECTED or untested at %s" % [k for k, v in support.items() if not v]
say("VERDICT:", verdict)
json.dump(dict(rows=rows, support={str(k): v for k, v in support.items()}, fails=fails, verdict=verdict), open("r3d.json", "w"), indent=1)
open("r3d.log", "w").write("\n".join(log) + "\n")
sys.exit(1 if fails else 0)
