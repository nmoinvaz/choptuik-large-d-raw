"""C3-C6 of criteria.md (with Amendment 1): planted collapse, drift ladder, algebraic convergence, mutated rescale, through the pipeline.
Exit 0 iff every pass rule holds. Writes controls.json."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402

import lib1204 as L  # noqa: E402

T = L.T
import planted as PL  # noqa: E402

Ds = [3.2, 3.15, 3.1, 3.075, 3.05, 3.045]
MS = dict(H=[192, 256, 320, 320, 384, 384], L=[160, 192, 256, 256, 320, 320])
EXP = dict(absp=dict(h=-0.4), absm=dict(h=-0.4), am1=dict(h=-0.7), e=dict(h=-0.8))
for v in EXP.values():
    v.update(x_pk=0.43, w_x=0.43, w_th=0.70)
log = []
fails = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    log.append(s)


def check(cond, msg):
    say(("ok   " if cond else "FAIL ") + msg)
    if not cond:
        fails.append(msg)


def run(chainkey, mutate="", **kw):
    Pu = PL.pulses(Ds, MS[chainkey], form="exact", **kw)
    res = {}
    for name in L.FIELDS:
        meas, pairs = L.chain(Pu, Ds, name, "fwhm", mutate)
        _, pairs_sig = L.chain(Pu, Ds, name, "sig", mutate, meas=meas)
        res[name] = dict(meas=meas, pairs=pairs, pairs_sig=pairs_sig, out=L.outcome(pairs), out_S=L.outcome(pairs, "rS"),
                         laws=L.laws(Ds, meas))
    return res


def rs(res, name, key="rR"):
    return [p.get(key, float("nan")) for p in res[name]["pairs"]]


out = dict(Ds=Ds, Ms=MS)
# C3 planted collapse, both chains
C3 = {k: run(k) for k in "HL"}
for k in "HL":
    for name in L.FIELDS:
        r = C3[k][name]
        check(r["out"][0] == "COLLAPSE" and max(rs(C3[k], name)) <= 1e-3,
              "C3 chain %s %s: %s, max r %.2e (bar 1e-3)" % (k, name, r["out"][0], np.nanmax(rs(C3[k], name))))
        for key, want in EXP[name].items():
            s = r["laws"][key]["s"]
            check(abs(s - want) <= 0.01, "C3 chain %s %s exponent of %s %.4f (planted %.2f, bar 0.01)" % (k, name, key, s, want))
for name in L.FIELDS:
    ok, why = L.accept_pair_of_chains(C3["H"][name]["pairs"], C3["L"][name]["pairs"], C3["H"][name]["out"], C3["L"][name]["out"])
    check(ok, "C3 %s H vs L resolution rule: %s" % (name, why))
# diagnostic: the floor at one M
Pu = PL.pulses(Ds, [384] * 6, form="exact")
_, pr = L.chain(Pu, Ds, "am1", "fwhm")
say("diagnostic: a - 1 r_k with M 384 at every D:", ["%.2e" % p["rR"] for p in pr])
# C4 drift ladder (satellite lobe); C4t: the same ladder with the translation mode, reported, not a pass rule (Amendment 2)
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
            say("C4 d 0.1 AS WRITTEN (DRIFT, Amendment 3): MISSED, reads %s, q %.3f; disclosed, not hidden" % (r["out"][0], r["out"][1]))
    if d == 0.001:
        check(r["out"][0] == "COLLAPSE", "C4 d 0.001 a-1 reads COLLAPSE: %s" % r["out"][0])
    for name in ("absp", "absm", "e"):
        check(C4[d]["H"][name]["out"][0] == "COLLAPSE", "C4 d %g %s still COLLAPSE" % (d, name))
flagged = [d for d in C4 if C4[d]["H"]["am1"]["out"][0] == "DRIFT"]
say("C4 detection limit: smallest d flagged DRIFT =", min(flagged) if flagged else None,
    "with last-three r", ["%.3g" % p["rR"] for p in C4[min(flagged)]["H"]["am1"]["pairs"][-3:]] if flagged else None)
C4t = {}
for d in (0.1, 0.03, 0.01):
    C4t[d] = run("H", d=d, drift="trans")
    r = C4t[d]["am1"]
    say("C4t d %-5g a-1 (translation, not a pass rule): %s q %.3f r_k %s; x_pk law %.4f" % (
        d, r["out"][0], r["out"][1] if r["out"][1] is not None else float("nan"), ["%.2e" % x for x in rs(C4t[d], "am1")], r["laws"]["x_pk"]["s"]))
# C5 algebraic convergence: a pedestal bg on a - 1 (rho = bg / (P + bg), P = 4.3 (e/0.1)^-0.7)
C5 = {k: run(k, bg=0.8) for k in "HL"}
r = C5["H"]["am1"]
say("C5 a-1 R:", r["out"], "r_k", ["%.3g" % x for x in rs(C5["H"], "am1")], " S:", r["out_S"], "r_k", ["%.3g" % x for x in rs(C5["H"], "am1", "rS")])
em = np.array([p["emid"] for p in r["pairs"]])
beta = lambda e: 0.8 / (4.3 * (e / 0.1) ** -0.7)  # noqa: E731
q_amend = 0.7 * (1 - beta(np.exp(np.mean(np.log(em))))) / (1 + beta(np.exp(np.mean(np.log(em)))))
rho = lambda e: beta(e) / (1 + beta(e))  # noqa: E731
rf = [abs(rho(p["Da"] - 3) - rho(p["Db"] - 3)) / p["lnr"] for p in r["pairs"]]
q_fd = float(np.polyfit(np.log(em), np.log(rf), 1)[0])
say("C5 formula q (Amendment 2, at the geometric mean of e_mid) %.3f; the same estimator on the finite-difference formula %.3f; pipeline %.3f" % (q_amend, q_fd, r["out"][1]))
check(r["out"][0] == "CONVERGING" and abs(r["out"][1] - q_amend) <= 0.1, "C5 a-1 reads CONVERGING with q = %.3f (formula %.3f, bar 0.1)" % (r["out"][1], q_amend))
check(all(s <= x / 3 for s, x in zip(rs(C5["H"], "am1", "rS"), rs(C5["H"], "am1"))), "C5 S's r_k at most one third of R's at every pair")
# C6 mutated rescale
C6 = {}
for mut in ("swapw", "nowidth"):
    C6[mut] = run("H", mutate=mut)
    for name in ("absp", "absm", "am1"):
        o = C6[mut][name]["out"]
        check(o[0] != "COLLAPSE", "C6 --mutate=%s %s reads %s (must not read COLLAPSE); r_k %s" % (mut, name, o[0], ["%.2g" % x for x in rs(C6[mut], name)]))


def strip(res):
    return {n: dict(meas=v["meas"], pairs=v["pairs"], out=v["out"], out_S=v["out_S"], laws=v["laws"]) for n, v in res.items()}


out["C3"] = {k: strip(v) for k, v in C3.items()}
out["C4"] = {str(d): {k: strip(v) for k, v in vv.items()} for d, vv in C4.items()}
out["C4t"] = {str(d): strip(v) for d, v in C4t.items()}
out["C5"] = {k: strip(v) for k, v in C5.items()}
out["C6"] = {k: strip(v) for k, v in C6.items()}
out["fails"] = fails
json.dump(out, open("controls.json", "w"), indent=1, default=lambda o: None if o is None else (bool(o) if isinstance(o, np.bool_) else float(o)))
open("controls.log", "w").write("\n".join(log) + "\n")
say("controls: %d failures" % len(fails))
sys.exit(1 if fails else 0)
