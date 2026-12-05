"""R1, R2 and R3' (Amendment 6) of criteria.md Stage 3 with their controls. Exit 0 iff every rule holds. Writes r123.json and r123.log."""
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402

import files3 as F3  # noqa: E402
import lib1204 as L  # noqa: E402
import tilt1204 as T  # noqa: E402

log, fails, out = [], [], {}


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


def worst(r):
    return max(s["err"] for s in r["seg"])


# R1
say("== R1: the tilted reader reproduces every stored next node (bar 1e-8); control nowarp must exceed 1e-6 or be non-finite")
out["R1"] = []
for which, lst in (("H", F3.HX_ADDED), ("L", F3.LX_ADDED)):
    for D, f in lst:
        t = time.time()
        r = T.sample_tilted(f)
        v = [s for s in r["seg"] if s.get("valley")][0]
        w = worst(r)
        c = T.sample_tilted(f, mutate="nowarp")
        vc = [s for s in c["seg"] if s.get("valley")][0]
        wc = vc["err"]
        say("%s D %.5f M %d: worst segment error %.2e (valley %.2e, margin min %.3e, %d steps, nwarn %d); nowarp valley error %.2e (%.1fs)" % (
            which, D, r["M"], w, v["err"], v["margin"], v["nsteps"], r["nwarn"], wc, time.time() - t))
        check(w <= 1e-8, "R1 %s D %.5f worst segment error %.2e <= 1e-8" % (which, D, w))
        check(v["margin"] > 0, "R1 %s D %.5f min denominator %.3e > 0 (the reader stays off x = c)" % (which, D, v["margin"]))
        check(not (wc <= 1e-6), "R1 control nowarp fires at %s D %.5f (%.2e > 1e-6)" % (which, D, wc))
        out["R1"].append(dict(chain=which, D=D, M=r["M"], worst=w, valley_err=v["err"], margin=v["margin"], nsteps=v["nsteps"], nowarp=wc))

# R2
say("")
say("== R2: tilted reader against the straight reader on x-chart states, band x in (0.01, 0.02); bar 1e-7 relative; control noinvert must exceed 1e-5")
out["R2"] = []
band = (L.XGRID > 0.01) & (L.XGRID < 0.02)
for D, f in F3.XCHART:
    a = L.sample_state(f)
    b = T.sample_tilted(f)
    c = T.sample_tilted(f, mutate="noinvert")
    row = dict(D=D)
    for k in "pma":
        sc = np.abs(a[k][band]).max()
        d = float(np.abs(a[k][band] - b[k][band]).max() / sc)
        dc = float(np.abs(a[k][band] - c[k][band]).max() / sc)
        row[k] = d
        row[k + "_noinvert"] = dc
        check(d <= 1e-7, "R2 D %.4f %s band difference %.2e <= 1e-7" % (D, k, d))
        check(dc > 1e-5, "R2 control noinvert fires at D %.4f %s (%.2e > 1e-5)" % (D, k, dc))
    out["R2"].append(row)

# R3' (Amendment 6): march-tolerance independence of the valley segment
say("")
say("== R3': valley march at (rtol 1e-9, atol 1e-11) against the default (1e-12, 1e-14): sup R <= 1e-6 per field where valid; control (1e-4, 1e-6) must exceed 1e-6")
say("   a field whose control does not fire at a state is reported as not covered there")
out["R3"] = []
for D, f in [(3.0425, F3.PLAN_PAIRS[0][1]), (3.0425, F3.PLAN_PAIRS[1][1]), (3.040, F3.PLAN_PAIRS[2][1]), F3.HX_ADDED[-1], F3.LX_ADDED[-1]]:
    r0 = T.sample_tilted(f)
    r1 = T.sample_tilted(f, vtol=(1e-9, 1e-11))
    rc = T.sample_tilted(f, vtol=(1e-4, 1e-6))
    P0, P1, Pc = pulse(r0), pulse(r1), pulse(rc)
    for name in L.FIELDS:
        m0, m1, mc = L.measure(P0, name), L.measure(P1, name), L.measure(Pc, name)
        pr = L.pair(P0, m0, P1, m1, name, "fwhm")
        pc = L.pair(P0, m0, Pc, mc, name, "fwhm")
        fire = bool(pc["valid"] and pc["supR"] > 1e-6)
        row = dict(D=D, M=r0["M"], field=name, valid=bool(pr["valid"]), sup=pr.get("supR"), ctl_valid=bool(pc["valid"]), ctl_sup=pc.get("supR"), covered=fire)
        out["R3"].append(row)
        say("R3' D %.5f M %d %-5s tol 1e-9: %s; control 1e-4: %s" % (D, r0["M"], name, ("sup R %.2e" % pr["supR"]) if pr["valid"] else "not valid",
                                                                     ("sup R %.2e" % pc["supR"]) if pc["valid"] else "not valid"))
        if not pr["valid"]:
            continue
        if fire:
            check(pr["supR"] <= 1e-6, "R3' D %.5f M %d %s sup R %.2e <= 1e-6 (control fires: %.2e)" % (D, r0["M"], name, pr["supR"], pc["supR"]))
        else:
            say("     not covered: the control does not fire for %s at D %.5f M %d" % (name, D, r0["M"]))
check(any(r["covered"] for r in out["R3"]), "R3' the control fires for at least one field and state")
# the plan variants are reported, not tested: their nodes are the parents' bits
say("")
say("== plan variants (reported): max node difference of the stored p, m, a, c against the parent")
for D, f1, f2 in F3.PLAN_PAIRS:
    S1, S2 = L.load(f1), L.load(f2)
    dmax = max(float(np.abs(n1[k] - n2[k]).max()) for n1, n2 in zip(S1["nodes"], S2["nodes"]) for k in ("p", "m", "a", "c"))
    say("plan pair D %.4f %s vs %s: %d nodes, max difference %.3e" % (D, os.path.basename(f1), os.path.basename(f2), len(S1["nodes"]), dmax))
    out.setdefault("plan", []).append(dict(D=D, f1=os.path.basename(f1), f2=os.path.basename(f2), dmax=dmax))

json.dump(dict(out=out, fails=fails), open("r123.json", "w"), indent=1, default=lambda o: None if o is None else (bool(o) if isinstance(o, np.bool_) else float(o)))
open("r123.log", "w").write("\n".join(log) + "\n")
say("R1, R2, R3': %d failures" % len(fails))
sys.exit(1 if fails else 0)
