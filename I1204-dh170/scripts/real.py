"""Real-data run of criteria.md (steps 1 and 2): chain H and chain L at the six D, four fields, pairs, outcomes, laws, C7.
python -I real.py [--set=primary]   writes real_primary.json and real_primary.log; exit 0 when it ran (the verdict is in the log)"""
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402

import files1204 as F  # noqa: E402
import lib1204 as L  # noqa: E402

log = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    log.append(s)


def pulse(path):
    t = time.time()
    r = L.sample_state(path)
    return L.Pulse(r["D"], r["M"], r["p"], r["m"], r["a"]), r, time.time() - t


chains = {}
for which in "HL":
    cc = F.chain(which)
    Ds = [D for D, _ in cc]
    Pu = []
    for D, f in cc:
        P, r, sec = pulse(f)
        say("sampled %s D %.4f M %d worst march error %.2e nwarn %d %.1fs" % (which, D, r["M"], max(s["err"] for s in r["seg"]), r["nwarn"], sec))
        Pu.append(P)
    chains[which] = dict(Ds=Ds, P=Pu)
Ds = chains["H"]["Ds"]
res = {}
for which in "HL":
    res[which] = {}
    for name in L.FIELDS:
        meas = [L.measure(P, name) for P in chains[which]["P"]]
        r = dict(meas=meas)
        for kind in ("fwhm", "sig"):
            _, pairs = L.chain(chains[which]["P"], Ds, name, kind, meas=meas)
            r[kind] = dict(pairs=pairs, R=L.outcome(pairs), S=L.outcome(pairs, "rS"))
        r["laws"] = L.laws(Ds, meas)
        res[which][name] = r

for name in L.FIELDS:
    say("")
    say("== field %s, chain H: measurements (D descending)" % name)
    say("   D      h         x_pk      th_pk     w_x       w_th      sig_x     sig_th    b         open  edge")
    for D, m in zip(Ds, res["H"][name]["meas"]):
        say("   %.4f %-9.5g %-9.5g %-9.5g %-9.4g %-9.4g %-9.4g %-9.4g %-9.4g %-5s %s" % (
            D, m["h"], m["x_pk"], m["th_pk"], m["w_x"], m["w_th"], m["sig_x"], m["sig_th"], m["b"], m["open"], m["edge"]))
    for kind in ("fwhm", "sig"):
        rr = res["H"][name][kind]
        say("   pairs (%s widths), chain H: D_a->D_b  supR  rmsR  rR  validR | supS rS validS" % kind)
        for p in rr["pairs"]:
            say("     %.4f->%.4f  %s  %s  %s  %s | %s %s %s" % (
                p["Da"], p["Db"], "%.4g" % p["supR"] if p["valid"] else "-", "%.4g" % p["rmsR"] if p["valid"] else "-",
                "%.4g" % p["rR"] if p["valid"] else "-", p["valid"], "%.4g" % p["supS"] if p["validS"] else "-",
                "%.4g" % p["rS"] if p["validS"] else "-", p["validS"]))
        okR = L.accept_pair_of_chains(rr["pairs"], res["L"][name][kind]["pairs"], rr["R"], res["L"][name][kind]["R"])
        okS = L.accept_pair_of_chains(rr["pairs"], res["L"][name][kind]["pairs"], rr["S"], res["L"][name][kind]["S"], key="rS")
        say("   OUTCOME (%s, R) chain H %s q %s | chain L %s | resolution %s %s" % (
            kind, rr["R"][0], "%.3f" % rr["R"][1] if rr["R"][1] is not None else None, res["L"][name][kind]["R"][0], okR[0], okR[1]))
        say("   outcome (%s, S) chain H %s q %s | chain L %s | resolution %s %s" % (
            kind, rr["S"][0], "%.3f" % rr["S"][1] if rr["S"][1] is not None else None, res["L"][name][kind]["S"][0], okS[0], okS[1]))
        rr["resolved_R"], rr["resolved_S"] = bool(okR[0]), bool(okS[0])
        rr["resolution_R_msg"], rr["resolution_S_msg"] = okR[1], okS[1]
    say("   r_k of chain L (fwhm, R):", ["%.4g" % p["rR"] if p["valid"] else "-" for p in res["L"][name]["fwhm"]["pairs"]])
    say("   laws, log y = a + s log eps (chain H; end spread = range over dropping the first or the last D; M spread = |s_H - s_L|; OLS se not printed as an error bar):")
    for k, v in res["H"][name]["laws"].items():
        vl = res["L"][name]["laws"][k]
        if v is None or vl is None:
            say("     %-6s not defined (non-positive or non-finite)" % k)
            continue
        say("     %-6s s %.4f  end spread %.4f  M spread %.4f  local slopes %s  power law %s" % (
            k, v["s"], v["end_spread"], abs(v["s"] - vl["s"]), ["%.3f" % x for x in v["local"]], v["power_law"]))
    # C7: same-D profile difference H against L
    say("   C7 same-D sup R, H against L (D: sup):")
    c7 = []
    for i, D in enumerate(Ds):
        pr = L.pair(chains["H"]["P"][i], res["H"][name]["meas"][i], chains["L"]["P"][i], res["L"][name]["meas"][i], name, "fwhm")
        c7.append(pr)
        say("     %.4f %s" % (D, "%.3g (valid)" % pr["supR"] if pr["valid"] else "- (not valid)"))
    res["H"][name]["c7"] = c7

# node-set spread at D 3.1
say("")
say("== C7 node-set at D 3.1, M 320 (three stored files of equal Delta): measurement and sup R against the first file")
ns = []
for tag, f in F.nodeset():
    P, r, sec = pulse(f)
    ns.append((tag, P))
nsres = {}
for name in L.FIELDS:
    ms = [L.measure(P, name) for _, P in ns]
    row = []
    for (tag, P), m in zip(ns, ms):
        pr = L.pair(ns[0][1], ms[0], P, m, name, "fwhm") if P is not ns[0][1] else None
        row.append(dict(tag=tag, h=m["h"], x_pk=m["x_pk"], th_pk=m["th_pk"], w_x=m["w_x"], w_th=m["w_th"], supR=(pr["supR"] if pr and pr["valid"] else None)))
        say("   %-4s %-20s h %.8g x_pk %.8g th_pk %.8g w_x %.6g w_th %.6g supR vs first %s" % (
            name, tag, m["h"], m["x_pk"], m["th_pk"], m["w_x"], m["w_th"], "%.3g" % pr["supR"] if pr and pr["valid"] else ("-" if pr else "(self)")))
    nsres[name] = row
    sups = [x["supR"] for x in row if x["supR"] is not None]
    say("   %-4s node-set spread max sup R %.3g (bar T/3 = %.4g): %s" % (name, max(sups) if sups else float("nan"), L.T / 3,
                                                                       "resolved" if sups and max(sups) <= L.T / 3 else "NOT resolved"))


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


json.dump(clean(dict(Ds=Ds, res=res, nodeset=nsres)), open("real_primary.json", "w"), indent=1)
open("real_primary.log", "w").write("\n".join(log) + "\n")
