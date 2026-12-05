"""#1214 E1 amendment E1-b: controls and minimal tolerance t* of every balance of balances_ext.json. python compare_ext3.py -> compare_ext3.log"""
import itertools
import json
import sys

import numpy as np
from scipy.optimize import linprog

import balance_ext as BE
from balance import lin

M = {}
for line in open("compare_ext.log"):
    if line.startswith("measured"):
        _, k, v, _, t = line.split()
        M[k] = (float(v), float(t))
vs, cases = BE.ext_systems()
Ap, Am, Au, be, ka, ga, ze, rp, ra, rc, sg = vs
CS = {k: (S, dl) for k, S, dl in cases}
log = []


def say(s=""):
    print(s)
    log.append(s)


def min_t(S, picks, target, delta_target=None, dl=None):
    """minimise t subject to the balance (equalities, inequalities >= 0) and |v - target_v| <= t for v in target (dict var -> value);
    returns t*, and the point. The balance's strict inequalities are taken as >= 0."""
    n = len(S.vs)
    A_eq, b_eq, A_ub, b_ub = [], [], [], []
    def add_ge(expr):   # expr >= 0 where expr = c.v + k (t is column n)
        c, k = lin(expr, S.vs)
        A_ub.append(np.append(-c, 0)); b_ub.append(k)
    for e in S.extra_eq:
        c, k = lin(e, S.vs); A_eq.append(np.append(c, 0)); b_eq.append(-k)
    for e in list(S.extra_ge) + list(S.strict_gt):
        add_ge(e)
    for name, Sx in picks.items():
        if Sx is None:
            continue
        terms = {l: ex for l, kd, ex in S.eqs[name]}
        Sl = list(Sx); ref = terms[Sl[0]]
        for l in Sl[1:]:
            c, k = lin(terms[l] - ref, S.vs); A_eq.append(np.append(c, 0)); b_eq.append(-k)
        for l, ex in terms.items():
            if l not in Sl:
                add_ge(ex - ref)
    for v, m in target.items():
        c, k = lin(v - m, S.vs)                 # v - m <= t  and  m - v <= t
        A_ub.append(np.append(c, -1)); b_ub.append(-k)
        A_ub.append(np.append(-c, -1)); b_ub.append(k)
    if delta_target is not None:
        c, k = lin(dl - delta_target, S.vs)
        A_ub.append(np.append(c, -1)); b_ub.append(-k)
        A_ub.append(np.append(-c, -1)); b_ub.append(k)
    cost = np.zeros(n + 1); cost[-1] = 1.0
    bnds = [(-20, 20)] * n + [(0, 100)]
    r = linprog(cost, A_ub=np.array(A_ub), b_ub=np.array(b_ub), A_eq=np.array(A_eq) if A_eq else None, b_eq=np.array(b_eq) if b_eq else None, bounds=bnds, method="highs")
    if r.status != 0:
        return None, None
    return float(r.x[-1]), r.x[:n]


rows = json.load(open("balances_ext.json"))
# c3: own point accepted (min_t with the row's own LP point as target must give t* <= 0.004 + rounding)
bad = 0
for r in rows:
    S, dl = CS[(r["case_pm"], r["case_xc"])]
    picks = {"a": frozenset(r["a"]), "c": None if r["c"] is None else frozenset(r["c"]), "p": frozenset(r["p"]), "m": frozenset(r["m"])}
    pt = r["point"]
    tgt = {Ap: pt[0], Am: pt[1], be: pt[3], rp: pt[7], ra: pt[8], sg: pt[10]}
    t, _ = min_t(S, picks, tgt)
    if t is None or t > 0.004:
        bad += 1
say("c3: rows whose own LP point is not recovered within 0.004 by the t* LP: %d of %d (must be 0)" % (bad, len(rows)))
# c4: t* at the measured point
best = []
for r in rows:
    S, dl = CS[(r["case_pm"], r["case_xc"])]
    picks = {"a": frozenset(r["a"]), "c": None if r["c"] is None else frozenset(r["c"]), "p": frozenset(r["p"]), "m": frozenset(r["m"])}
    bt = None
    for (pw, sw), aw in itertools.product((("rp_p", "sg_p"), ("rp_m", "sg_m")), ("ra", "re")):
        tgt = {Ap: M["Ap"][0], Am: M["Am"][0], be: M["beta"][0], rp: M[pw][0], sg: M[sw][0], ra: M[aw][0]}
        t, x = min_t(S, picks, tgt)
        if t is not None and (bt is None or t < bt[0]):
            names = ["Ap", "Am", "Au", "beta", "kappa", "gamma", "zeta", "rp", "ra", "rc", "sg"]
            dev = {n: (float(x[i]) - tgt[v]) for n, i, v in (("Ap", 0, Ap), ("Am", 1, Am), ("beta", 3, be), ("rp", 7, rp), ("ra", 8, ra), ("sg", 10, sg))}
            bt = (t, (pw, aw), dev, dict(zip(names, [round(float(v), 3) for v in x])))
    best.append((bt[0] if bt else 9e9, r, bt))
best.sort(key=lambda z: z[0])
ts = np.array([b[0] for b in best])
say("c4: t* over the %d rows: min %.4f, 5th %.4f, median %.4f, max %.4f (measured tolerances are 0.004 to 0.019)" % (len(ts), ts.min(), np.sort(ts)[4], np.median(ts), ts.max()))
say("the 12 smallest t*, with the balance and where the box is farthest (deviation of the balance's nearest point from the measurement):")
seen = set()
k = 0
for t, r, bt in best:
    key = (tuple(r["a"]), r["c"] and tuple(r["c"]), tuple(r["p"]), tuple(r["m"]), tuple(r["rel_meas"]))
    if key in seen:
        continue
    seen.add(key)
    k += 1
    if k > 12:
        break
    far = max(bt[2], key=lambda n: abs(bt[2][n]))
    say("  t* %.4f | a%s c%s p%s m%s | %s %s | farthest %s %+.4f | variant %s | relations %s | point %s" % (t, "{" + ",".join(r["a"]) + "}", "none" if r["c"] is None else "{" + ",".join(r["c"]) + "}", "{" + ",".join(r["p"]) + "}", "{" + ",".join(r["m"]) + "}", r["case_pm"], r["case_xc"], far, bt[2][far], bt[1], "; ".join(r["rel_meas"]) or "none", bt[3]))
# regime: best t* among rows with kappa >= gamma (c >= x as in the data)
inr = [b for b in best if b[1]["case_xc"] != "kap<gam"]
say("c4: best t* among rows with kappa >= gamma (c/x >= 1, the data's regime): %.4f; among kappa < gamma: %.4f" % (inr[0][0], min(b[0] for b in best if b[1]["case_xc"] == "kap<gam")))
open("compare_ext3.log", "w").write("\n".join(log) + "\n")
sys.exit(0 if bad == 0 else 1)
