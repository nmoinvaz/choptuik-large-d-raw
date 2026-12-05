"""R3' of criteria.md Stage 3 as amended by Amendment 6c: convergence of the valley march with its tolerance, differences taken on the default reading's own window. Exit 0 iff every rule holds. Writes r3c.json and r3c.log."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402

import files3 as F3  # noqa: E402
import lib1204 as L  # noqa: E402
import tilt1204 as T  # noqa: E402

log, fails, rows = [], [], []
DEF, LOOSE = (1e-12, 1e-14), (1e-6, 1e-8)
RUNS = [(1e-9, 1e-11), (1e-10, 1e-12), (1e-11, 1e-13)]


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


def passes(d9, d10, d11):
    """Amendment 6c: not feeling the tolerance, or falling with it and the extrapolated error within 1e-6"""
    if d9 <= 1e-9:
        return True
    return d10 <= d9 / 3 and d11 <= d10 / 3 and d11 / 10 <= 1e-6


def dsup(P0, m0, P1, name):
    """sup |profile_1 - profile_0| on P0's own window (P0's x_pk, th_pk, h, widths), 41 x 41; None when that window is not valid"""
    xa, ta, lo, hi, em = L.window(m0, "fwhm")
    if not (lo <= -0.5 and hi >= 0.5 and em >= 0.5 and hi > lo and not m0["open"]):
        return None
    xi, eta = np.linspace(lo, hi, 41), np.linspace(-em, em, 41)
    d = L.profile(P1, name, m0, xa, ta, xi, eta, "R") - L.profile(P0, name, m0, xa, ta, xi, eta, "R")
    return float(np.abs(d).max())


say("== R3' (Amendment 6c): d_k = sup R of the reading at (1e-k, 1e-(k+2)) against the default (1e-12, 1e-14), k = 9, 10, 11; control (a) (1e-4, 1e-6) against the default; control (b) the same runs against a loose default (1e-6, 1e-8)")
for D, f in [(3.0425, F3.PLAN_PAIRS[0][1]), (3.0425, F3.PLAN_PAIRS[1][1]), (3.040, F3.PLAN_PAIRS[2][1]), F3.HX_ADDED[-1], F3.LX_ADDED[-1]]:
    P = {tol: pulse(T.sample_tilted(f, vtol=tol)) for tol in [DEF, LOOSE, (1e-4, 1e-6)] + RUNS}
    M = P[DEF].M
    for name in L.FIELDS:
        m0, ml = L.measure(P[DEF], name), L.measure(P[LOOSE], name)
        ca = dsup(P[DEF], m0, P[(1e-4, 1e-6)], name)
        d = [dsup(P[DEF], m0, P[t], name) for t in RUNS]
        dl = [dsup(P[LOOSE], ml, P[t], name) for t in RUNS]
        row = dict(D=D, M=M, field=name, d=d, ctl_a=ca, ctl_b_d=dl)
        rows.append(row)
        say("D %.5f M %d %-5s d_9,10,11 %s | control (a) %s | control (b) d against loose default %s" % (
            D, M, name, ["%.2e" % x if x is not None else "-" for x in d], "%.2e" % ca if ca is not None else "-", ["%.2e" % x if x is not None else "-" for x in dl]))
        if None in d or ca is None:
            say("     a reading not valid: not tested")
            continue
        if not ca > 1e-6:
            say("     not covered: control (a) does not fire for %s at D %.5f M %d" % (name, D, M))
            continue
        ok = passes(*d)
        check(ok, "R3' D %.5f M %d %s: d %s, E %.2e" % (D, M, name, ["%.2e" % x for x in d], d[2] / 10))
        if None in dl:
            check(False, "R3' control (b) D %.5f M %d %s: loose-default comparison not valid" % (D, M, name))
        else:
            check(not passes(*dl), "R3' control (b) flags the loose default at D %.5f M %d %s: d %s" % (D, M, name, ["%.2e" % x for x in dl]))
check(sum(1 for r in rows if r["ctl_a"] is not None and r["ctl_a"] > 1e-6) >= 10, "R3' at least 10 (field, state) rows covered")
json.dump(dict(rows=rows, fails=fails), open("r3c.json", "w"), indent=1)
open("r3c.log", "w").write("\n".join(log) + "\n")
say("R3': %d failures" % len(fails))
sys.exit(1 if fails else 0)
