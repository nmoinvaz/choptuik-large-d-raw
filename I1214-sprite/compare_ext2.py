"""#1214 E1 amendment E1-a: LP box test of every balance of balances_ext.json against the measured exponents (REPORT.md).
python compare_ext2.py -> compare_ext2.log. Controls: shifted point (Ap + 0.2) -> 0 fits at level A; T1 toy accepts 0.8 / rejects 1.3."""
import itertools
import json
import sys

import numpy as np
import sympy as sp
from scipy.optimize import linprog

import balance_ext as BE
import balance as B

M = {}
for line in open("compare_ext.log"):
    if line.startswith("measured"):
        _, k, v, _, t = line.split()
        M[k] = (float(v), float(t))
log = []


def say(s=""):
    print(s)
    log.append(s)


vs, cases = BE.ext_systems()
Ap, Am, Au, be, ka, ga, ze, rp, ra, rc, sg = vs
CS = {k: (S, dl) for k, S, dl in cases}


def box_feasible(S, dl, picks, box, with_delta, shift=0.0):
    """S.feasible with extra box constraints (non-strict) on the measured exponents; returns bool"""
    saved_ge, saved_gt = list(S.extra_ge), list(S.strict_gt)
    try:
        for v, (m, t) in box.items():
            m = m + (shift if v == Ap else 0.0)
            S.extra_ge += [v - (m - t), (m + t) - v]
        if with_delta:
            m, t = M["delta"]
            S.extra_ge += [dl - (m - t), (m + t) - dl]
        S.strict_gt = []                        # strictness is relaxed to >= 0 under the tolerances
        S.extra_ge += saved_gt
        # the strict inequalities of the balance enter through feasible(); run it with margin allowed to be 0
        import balance as Bm
        old = Bm.MARGIN
        Bm.MARGIN = -1e-9
        try:
            ok, _, _ = S.feasible(picks)
        finally:
            Bm.MARGIN = old
        return ok
    finally:
        S.extra_ge, S.strict_gt = saved_ge, saved_gt


rows = json.load(open("balances_ext.json"))
variants = []
for (pw, sw), (aw) in itertools.product((("rp_p", "sg_p"), ("rp_m", "sg_m")), ("ra", "re")):
    variants.append(dict(Ap=M["Ap"], Am=M["Am"], beta=M["beta"], rp=M[pw], sg=M[sw], ra=M[aw]))
symmap = dict(Ap=Ap, Am=Am, beta=be, rp=rp, sg=sg, ra=ra)
res = []
for r in rows:
    S, dl = CS[(r["case_pm"], r["case_xc"])]
    picks = {"a": frozenset(r["a"]), "c": None if r["c"] is None else frozenset(r["c"]), "p": frozenset(r["p"]), "m": frozenset(r["m"])}
    out = {}
    for lvl, wd in (("A", False), ("B", True)):
        out[lvl] = any(box_feasible(S, dl, picks, {symmap[k]: v for k, v in var.items()}, wd) for var in variants)
    out["shiftA"] = any(box_feasible(S, dl, picks, {symmap[k]: v for k, v in var.items()}, False, shift=0.2) for var in variants)
    res.append(dict(r, fitA=out["A"], fitB=out["B"], fitshift=out["shiftA"]))
nA, nB, nS = sum(x["fitA"] for x in res), sum(x["fitB"] for x in res), sum(x["fitshift"] for x in res)
say("rows %d | level A (Ap, Am, beta, widths in the box) fits: %d | level B (plus delta = 2 max(Ap, Am) = 0.6009 +- tol) fits: %d | control Ap + 0.2: %d" % (len(res), nA, nB, nS))
for lvl, key in (("A", "fitA"), ("B", "fitB")):
    fit = [x for x in res if x[key]]
    say("level %s: fitting rows by x-vs-c case: %s" % (lvl, dict(__import__("collections").Counter(x["case_xc"] for x in fit))))
    ds = {}
    for x in fit:
        ds.setdefault((tuple(x["a"]), None if x["c"] is None else tuple(x["c"]), tuple(x["p"]), tuple(x["m"])), []).append(x)
    say("level %s: %d dominant sets fit" % (lvl, len(ds)))
    for k, v in list(ds.items())[:40]:
        say("   a%s c%s p%s m%s  cases %s  relations %s" % ("{" + ",".join(k[0]) + "}", "none" if k[1] is None else "{" + ",".join(k[1]) + "}", "{" + ",".join(k[2]) + "}", "{" + ",".join(k[3]) + "}",
                                                          sorted({x["case_xc"] for x in v}), sorted({"; ".join(x["rel_meas"]) for x in v})))
# control 2: toy T1 with its planted exponent
S1 = B.toy_system(1, 1, 0.30, False)
b = {"a": frozenset({"A2", "A3"})}
beta1 = S1.vs[0]
def toy_ok(bt):
    S1.extra_ge = [beta1, beta1 - (bt - 0.004), (bt + 0.004) - beta1]
    old = B.MARGIN; B.MARGIN = -1e-9
    try:
        return S1.feasible(b)[0]
    finally:
        B.MARGIN = old
t_ok, t_bad = toy_ok(0.80), toy_ok(1.30)
say("control: toy T1 balance {A2,A3} accepts beta = 0.80: %s, rejects beta = 1.30: %s" % (t_ok, not t_bad))
json.dump([{k: v for k, v in x.items() if k not in ("point",)} for x in res], open("compare_ext2.json", "w"))
open("compare_ext2.log", "w").write("\n".join(log) + "\n")
sys.exit(0 if (t_ok and not t_bad and nS == 0) else 1)
