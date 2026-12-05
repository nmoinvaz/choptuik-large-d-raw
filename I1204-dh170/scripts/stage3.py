"""Real-data run of criteria.md Stage 3: chains HX (M 192 ... 384, D 3.2 ... 3.033) and LX (M 160 ... 320, D 3.2 ... 3.031), four fields, pairs, outcomes, laws.
D >= 3.045 is read by the primary straight reader (lib1204.sample_state), D < 3.045 by the tilted reader (tilt1204.sample_tilted).
python -I stage3.py   writes stage3.json and stage3.log; exit 0 when it ran (the verdict is in the log). Needs controls3.json (the planted floors)."""
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402

import files3 as F3  # noqa: E402
import lib1204 as L  # noqa: E402
import rules3 as R3  # noqa: E402
import tilt1204 as T  # noqa: E402

T0 = L.T
log = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    log.append(s)


def read(D, f):
    t = time.time()
    r = L.sample_state(f) if D > 3.0449 else T.sample_tilted(f)
    return L.Pulse(r["D"], r["M"], r["p"], r["m"], r["a"]), r, time.time() - t


def valley_fraction(m):
    """share of the pair window's x extent (FWHM kind, +-1 width) inside the valley segment (0.01, 0.02)"""
    lo, hi = m["x_pk"] - m["w_x"], m["x_pk"] + m["w_x"]
    return max(0.0, min(hi, 0.02) - max(lo, 0.01)) / (hi - lo)


ctl = json.load(open("controls3.json"))
# pre-flight: the resolution rule must accept the planted chains (as controls3 did) and must reject a planted pair shifted by 3 bounds
for name in L.FIELDS:
    pH, pL = ctl["C3"]["H"][name], ctl["C3"]["L"][name]
    ok, msg = R3.accept3(pH, pL)
    mut = json.loads(json.dumps(pL))
    k = next(i for i, p in enumerate(mut["pairs"]) if p["valid"])
    mut["pairs"][k]["rR"] += 3 * max(T0 / 2, 0.3 * mut["pairs"][k]["rR"])
    ok2, msg2 = R3.accept3(pH, mut)
    say("pre-flight resolution rule on planted C3 %-5s accepts: %s (%s); with pair %d shifted by 3 bounds accepts: %s (%s)" % (name, ok, msg, k, ok2, msg2))
    if not ok or ok2:
        say("STOP: the resolution rule does not behave on planted data")
        open("stage3.log", "w").write("\n".join(log) + "\n")
        sys.exit(2)
chains, bad = {}, []
for which in "HL":
    cc = F3.chain(which)
    Ds = [D for D, _ in cc]
    assert Ds == ctl["DS"][which], (which, Ds, ctl["DS"][which])
    Pu, seg = [], []
    for D, f in cc:
        P, r, sec = read(D, f)
        w = max(s["err"] for s in r["seg"])
        say("sampled %sX D %.5f M %d worst segment error %.2e nwarn %d %.1fs (%s)" % (which, D, r["M"], w, r["nwarn"], sec, "straight" if D > 3.0449 else "tilted"))
        if not w <= 1e-8:
            bad.append((which, D, w))
        Pu.append(P)
    chains[which] = dict(Ds=Ds, P=Pu, ib=Ds.index(3.0425))
if bad:
    say("STOP: end-node error above 1e-8 at", bad)
    open("stage3.log", "w").write("\n".join(log) + "\n")
    sys.exit(2)

res = {}
for which in "HL":
    Ds, Pu, ib = chains[which]["Ds"], chains[which]["P"], chains[which]["ib"]
    res[which] = {}
    for name in L.FIELDS:
        meas = [L.measure(P, name) for P in Pu]
        r = dict(meas=meas)
        for kind in ("fwhm", "sig"):
            _, pairs = L.chain(Pu, Ds, name, kind, meas=meas)
            r[kind] = dict(pairs=pairs, R=L.outcome(pairs), S=L.outcome(pairs, "rS"))
        r["pairs"], r["out"] = r["fwhm"]["pairs"], r["fwhm"]["R"]
        r["base"] = R3.baseline(Pu, Ds, meas, ib, name)
        sel = [i for i, D in enumerate(Ds) if D <= 3.0451]
        r["laws"] = L.laws(Ds, meas)
        r["laws_low"] = L.laws([Ds[i] for i in sel], [meas[i] for i in sel])
        res[which][name] = r

for name in L.FIELDS:
    say("")
    say("== field %s" % name)
    for which in "HL":
        Ds = chains[which]["Ds"]
        say("   chain %sX measurements (D descending): D, h, x_pk, th_pk, w_x, w_th, sig_x, sig_th, b, open, edge, valley share of the window" % which)
        for D, m in zip(Ds, res[which][name]["meas"]):
            say("   %.5f %-9.5g %-9.5g %-9.5g %-9.4g %-9.4g %-9.4g %-9.4g %-9.4g %-5s %-5s %.2f" % (
                D, m["h"], m["x_pk"], m["th_pk"], m["w_x"], m["w_th"], m["sig_x"], m["sig_th"], m["b"], m["open"], m["edge"], valley_fraction(m)))
    for which in "HL":
        rr = res[which][name]
        floor = {(round(p["Da"], 6), round(p["Db"], 6)): p for p in ctl["C3"][which][name]["pairs"]}
        for kind in ("fwhm", "sig"):
            say("   pairs (%s widths), chain %sX: D_a->D_b  lnr  supR  rR  | planted r (C3, fwhm) | supS rS | flags" % (kind, which))
            for p in rr[kind]["pairs"]:
                fl = floor.get((round(p["Da"], 6), round(p["Db"], 6)))
                pr = fl["rR"] if fl and fl["valid"] else None
                flag = ""
                if kind == "fwhm" and p["valid"] and pr is not None and p["rR"] < 3 * pr:
                    flag = "AT THE PLANTED NOISE"
                say("     %.5f->%.5f  %.4f  %s  %s | %s | %s %s | %s" % (
                    p["Da"], p["Db"], p["lnr"], "%.4g" % p["supR"] if p["valid"] else "-", "%.4g" % p["rR"] if p["valid"] else "-",
                    "%.2e" % pr if pr is not None else "-", "%.4g" % p["supS"] if p["validS"] else "-", "%.4g" % p["rS"] if p["validS"] else "-", flag))
            say("   outcome (%s) chain %sX: R %s q %s | S %s q %s" % (kind, which, rr[kind]["R"][0], "%.3f" % rr[kind]["R"][1] if rr[kind]["R"][1] is not None else None,
                                                                    rr[kind]["S"][0], "%.3f" % rr[kind]["S"][1] if rr[kind]["S"][1] is not None else None))
        b = rr["base"]
        say("   baseline pair 3.0425 -> last D, chain %sX: %s" % (which, ("supR %.4g lnr %.4f r %.4g" % (b["supR"], b["lnr"], b["r"])) if b["valid"] else "not valid"))
    ok, msg = R3.accept3(res["H"][name], res["L"][name])
    res["H"][name]["resolved"] = bool(ok)
    res["H"][name]["resolution_msg"] = msg
    say("   RESOLUTION (fwhm, R): %s %s" % (ok, msg))
    for which in "HL":
        say("   laws chain %sX, log y = a + s log eps (end spread = range over dropping the first or the last D):" % which)
        for lab, key in (("eps 0.2-0.033", "laws"), ("eps 0.045-0.033", "laws_low")):
            for k, v in res[which][name][key].items():
                if v is None:
                    say("     %-15s %-6s not defined" % (lab, k))
                else:
                    say("     %-15s %-6s s %.4f  end spread %.4f  local slopes %s" % (lab, k, v["s"], v["end_spread"], ["%.3f" % x for x in v["local"]]))
    # same-D H against L: the six primary D and 3.0425
    say("   same-D sup R, H against L (fwhm, R):")
    for i, D in enumerate(chains["H"]["Ds"]):
        if D in chains["L"]["Ds"]:
            j = chains["L"]["Ds"].index(D)
            pr = L.pair(chains["H"]["P"][i], res["H"][name]["meas"][i], chains["L"]["P"][j], res["L"][name]["meas"][j], name, "fwhm")
            say("     %.5f %s" % (D, "%.3g (valid)" % pr["supR"] if pr["valid"] else "- (not valid)"))

# secondary same-D comparison (reported only)
say("")
say("== secondary: same-D sup R, M 384 against M 320 at D 3.04315 and 3.0430 (reported only)")
for D, f384, f320 in F3.SAME_D:
    if not (os.path.exists(f384) and os.path.exists(f320)):
        say("   D %.5f: file missing (%s, %s)" % (D, os.path.exists(f384), os.path.exists(f320)))
        continue
    a, ra, _ = read(D, f384)
    b, rb, _ = read(D, f320)
    for name in L.FIELDS:
        ma, mb = L.measure(a, name), L.measure(b, name)
        pr = L.pair(a, ma, b, mb, name, "fwhm")
        say("   D %.5f %-5s worst segment error %.2e / %.2e: %s" % (D, name, max(s["err"] for s in ra["seg"]), max(s["err"] for s in rb["seg"]),
                                                                  "sup R %.3g" % pr["supR"] if pr["valid"] else "not valid"))

# the prediction written before the data, and the verdict by the rules
say("")
say("== prediction (criteria.md Stage 3): no COLLAPSE class and every valid r_k >= 0.1 at the added pairs, in both chains")
pred = True
for which in "HL":
    for name in L.FIELDS:
        rr = res[which][name]
        added = [p for p in rr["pairs"] if p["Db"] < 3.0449 and p["valid"]]
        lowest = min([p["rR"] for p in added], default=float("nan"))
        okp = rr["out"][0] != "COLLAPSE" and all(p["rR"] >= 0.1 for p in added)
        pred &= okp
        say("   chain %sX %-5s class %s, %d valid added pairs, smallest r_k %.4g: %s" % (which, name, rr["out"][0], len(added), lowest, "held" if okp else "MISSED"))
say("   prediction %s" % ("HELD" if pred else "MISSED"))
say("")
say("== verdict by the outcome and resolution rules (fwhm, R)")
for name in L.FIELDS:
    say("   %-5s HX %-10s LX %-10s resolved %s (%s)" % (name, res["H"][name]["out"][0], res["L"][name]["out"][0], res["H"][name]["resolved"], res["H"][name]["resolution_msg"]))
core = ("absp", "absm", "am1")
if all(res[w][n]["out"][0] == "COLLAPSE" and res["H"][n]["resolved"] for w in "HL" for n in core):
    say("   VERDICT: COLLAPSE (|p|, |m|, a - 1 all COLLAPSE in both chains, resolved)")
elif any(res[w][n]["out"][0] == "DRIFT" and res["H"][n]["resolved"] for w in "HL" for n in core):
    say("   VERDICT: NO COLLAPSE (at least one of |p|, |m|, a - 1 reads DRIFT, resolved)")
else:
    say("   VERDICT: UNRESOLVED (neither all-COLLAPSE nor a resolved DRIFT in |p|, |m|, a - 1)")


def clean(o):
    if isinstance(o, dict):
        return {k: clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [clean(v) for v in o]
    if isinstance(o, (np.bool_,)):
        return bool(o)
    if isinstance(o, (np.floating, np.integer)):
        return float(o)
    return o


json.dump(clean(dict(Ds={w: chains[w]["Ds"] for w in "HL"}, res=res)), open("stage3.json", "w"), indent=1)
open("stage3.log", "w").write("\n".join(log) + "\n")
