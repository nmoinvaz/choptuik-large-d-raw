"""Stage 3 baseline pair and resolution rule of criteria.md for stage3.py: copies of controls3.baseline and controls3.accept3 (unused name argument dropped).
stage3.py runs them on the stored planted C3 results before the real data: they must accept the planted chains and reject a planted r_k shifted by 3 times its bound."""
import numpy as np

import lib1204 as L

T = L.T


def baseline(Pu, Ds, meas, ib, name):
    """pair of D 3.0425 (index ib) against the chain's last D"""
    j = len(Ds) - 1
    pr = L.pair(Pu[ib], meas[ib], Pu[j], meas[j], name, "fwhm")
    lnr = float(np.log((Ds[ib] - 3.0) / (Ds[j] - 3.0)))
    return dict(valid=bool(pr["valid"]), supR=pr.get("supR"), r=(pr["supR"] / lnr if pr["valid"] else None), lnr=lnr)


def accept3(rH, rL, t=T):
    """same class; every pair both chains share agrees (validity, and r within max(T/2, 30%)); the baseline pair agrees"""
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
