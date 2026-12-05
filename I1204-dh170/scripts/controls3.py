"""R4 of criteria.md Stage 3 (C3 bar as amended by Amendment 6): planted collapse, drift ladder, pedestal (reported), mutated rescale, on the extended ladders HX and LX (D and M of the stored
states), through the same pipeline. The Stage 3 resolution rule (same class; shared pairs and the baseline pair 3.0425 -> last D agree). Exit 0 iff every pass rule
holds. Writes controls3.json and controls3.log."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402

import files3 as F3  # noqa: E402
import lib1204 as L  # noqa: E402
import planted as PL  # noqa: E402

T = L.T


def msize(f):
    return int(json.loads(str(np.load(f, allow_pickle=False)["meta"]))["M"])


CH = {k: F3.chain(k) for k in "HL"}
DS = {k: [D for D, _ in CH[k]] for k in "HL"}
MS = {k: [msize(f) for _, f in CH[k]] for k in "HL"}
IB = {k: DS[k].index(3.0425) for k in "HL"}
EXP = dict(absp=dict(h=-0.4), absm=dict(h=-0.4), am1=dict(h=-0.7), e=dict(h=-0.8))
for v in EXP.values():
    v.update(x_pk=0.43, w_x=0.43, w_th=0.70)
log, fails = [], []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    log.append(s)


def check(cond, msg):
    say(("ok   " if cond else "FAIL ") + msg)
    if not cond:
        fails.append(msg)


def baseline(Pu, Ds, meas, k, name):
    """pair of D 3.0425 against the chain's last D"""
    i, j = IB[k], len(Ds) - 1
    pr = L.pair(Pu[i], meas[i], Pu[j], meas[j], name, "fwhm")
    lnr = float(np.log((Ds[i] - 3.0) / (Ds[j] - 3.0)))
    return dict(valid=bool(pr["valid"]), supR=pr.get("supR"), r=(pr["supR"] / lnr if pr["valid"] else None), lnr=lnr)


def accept3(rH, rL, name, t=T):
    """Stage 3 resolution rule"""
    if rH["out"][0] != rL["out"][0]:
        return False, "class differs (H %s, L %s)" % (rH["out"][0], rL["out"][0])
    shared = {(round(p["Da"], 6), round(p["Db"], 6)): p for p in rL["pairs"]}
    for a in rH["pairs"]:
        b = shared.get((round(a["Da"], 6), round(a["Db"], 6)))
        if b is None:
            continue
        if a["valid"] != b["valid"]:
            return False, "validity differs at %.4f-%.4f: H %s L %s" % (a["Da"], a["Db"], a["valid"], b["valid"])
        if a["valid"] and abs(a["rR"] - b["rR"]) > max(t / 2, 0.3 * a["rR"]):
            return False, "r differs at %.4f-%.4f: H %.4g L %.4g" % (a["Da"], a["Db"], a["rR"], b["rR"])
    a, b = rH["base"], rL["base"]
    if a["valid"] != b["valid"]:
        return False, "baseline validity differs: H %s L %s" % (a["valid"], b["valid"])
    if a["valid"] and abs(a["r"] - b["r"]) > max(t / 2, 0.3 * a["r"]):
        return False, "baseline r differs: H %.4g L %.4g" % (a["r"], b["r"])
    return True, "ok"


def run(k, mutate="", **kw):
    Pu = PL.pulses(DS[k], MS[k], form="exact", **kw)
    res = {}
    for name in L.FIELDS:
        meas, pairs = L.chain(Pu, DS[k], name, "fwhm", mutate)
        _, pairs_sig = L.chain(Pu, DS[k], name, "sig", mutate, meas=meas)
        res[name] = dict(meas=meas, pairs=pairs, pairs_sig=pairs_sig, out=L.outcome(pairs), out_S=L.outcome(pairs, "rS"),
                         laws=L.laws(DS[k], meas), base=baseline(Pu, DS[k], meas, k, name))
    return res


def rs(res, name, key="rR"):
    return [p.get(key, float("nan")) for p in res[name]["pairs"]]


out = dict(DS=DS, MS=MS)
say("HX D", DS["H"], "M", MS["H"])
say("LX D", DS["L"], "M", MS["L"])
C3 = {k: run(k) for k in "HL"}
for k in "HL":
    for name in L.FIELDS:
        r = C3[k][name]
        check(r["out"][0] == "COLLAPSE" and np.nanmax(rs(C3[k], name)) < T,
              "C3 chain %s %s: %s, max r %.2e (bar T = %g; the bar as first written, 1e-3, is reported: %s)" % (
                  k, name, r["out"][0], np.nanmax(rs(C3[k], name)), T, "met" if np.nanmax(rs(C3[k], name)) <= 1e-3 else "MISSED"))
        for key, want in EXP[name].items():
            s = r["laws"][key]["s"]
            check(abs(s - want) <= 0.01, "C3 chain %s %s exponent of %s %.4f (planted %.2f, bar 0.01)" % (k, name, key, s, want))
for name in L.FIELDS:
    ok, why = accept3(C3["H"][name], C3["L"][name], name)
    check(ok, "C3 %s H vs L Stage 3 resolution rule: %s" % (name, why))
C4 = {}
for d in (0.1, 0.03, 0.01, 0.003, 0.001):
    C4[d] = {k: run(k, d=d) for k in "HL"}
    for k in "HL":
        r = C4[d][k]["am1"]
        say("C4 d %-5g chain %s a-1: %s q %.3f r_k %s" % (d, k, r["out"][0], r["out"][1] if r["out"][1] is not None else float("nan"), ["%.2e" % x for x in rs(C4[d][k], "am1")]))
    r = C4[d]["H"]["am1"]
    if d >= 0.03:
        last = [p["rR"] for p in r["pairs"][-3:]]
        want = ("DRIFT",) if d == 0.03 else ("DRIFT", "CONVERGING")
        check(r["out"][0] in want, "C4 d %g a-1 reads one of %s (chain H): %s, q %.3f" % (d, want, r["out"][0], r["out"][1]))
        check(all(T <= x for x in last) and all(d / 2 <= x <= 2 * d for x in last),
              "C4 d %g realized r_k of the last three pairs %s all >= T and within a factor 2 of d" % (d, ["%.3g" % x for x in last]))
        if d == 0.1 and r["out"][0] != "DRIFT":
            say("C4 d 0.1 AS WRITTEN (DRIFT): reads %s, q %.3f; the primary run's Amendment 3 allowance applies, disclosed" % (r["out"][0], r["out"][1]))
    if d == 0.001:
        check(r["out"][0] == "COLLAPSE", "C4 d 0.001 a-1 reads COLLAPSE: %s" % r["out"][0])
    for name in ("absp", "absm", "e"):
        check(C4[d]["H"][name]["out"][0] == "COLLAPSE", "C4 d %g %s still COLLAPSE" % (d, name))
flagged = [d for d in C4 if C4[d]["H"]["am1"]["out"][0] == "DRIFT"]
say("C4 detection limit: smallest d flagged DRIFT =", min(flagged) if flagged else None)
C5 = {k: run(k, bg=0.8) for k in "HL"}
r = C5["H"]["am1"]
say("C5 (reported, not a rule) a-1 R:", r["out"], "r_k", ["%.3g" % x for x in rs(C5["H"], "am1")], " S:", r["out_S"], "r_k", ["%.3g" % x for x in rs(C5["H"], "am1", "rS")])
C6 = {}
for mut in ("swapw", "nowidth"):
    C6[mut] = run("H", mutate=mut)
    for name in ("absp", "absm", "am1"):
        o = C6[mut][name]["out"]
        check(o[0] != "COLLAPSE", "C6 --mutate=%s %s reads %s (must not read COLLAPSE); r_k %s" % (mut, name, o[0], ["%.2g" % x for x in rs(C6[mut], name)]))


def strip(res):
    return {n: dict(meas=v["meas"], pairs=v["pairs"], out=v["out"], out_S=v["out_S"], laws=v["laws"], base=v["base"]) for n, v in res.items()}


out["C3"] = {k: strip(v) for k, v in C3.items()}
out["C4"] = {str(d): {k: strip(v) for k, v in vv.items()} for d, vv in C4.items()}
out["C5"] = {k: strip(v) for k, v in C5.items()}
out["C6"] = {k: strip(v) for k, v in C6.items()}
out["fails"] = fails
json.dump(out, open("controls3.json", "w"), indent=1, default=lambda o: None if o is None else (bool(o) if isinstance(o, np.bool_) else float(o)))
open("controls3.log", "w").write("\n".join(log) + "\n")
say("controls3: %d failures" % len(fails))
sys.exit(1 if fails else 0)
