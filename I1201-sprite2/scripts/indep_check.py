#!/usr/bin/env python3
"""Independent recomputation (mpmath, 60 digits; no fitlib, la or numpy in the fits) of the real-data LOO scores and predictions of the
primary cell (model C, window 0.05) for the best F, L, P (fixed theta) and Q (fixed theta) of the stored run.
   indep_check.py TABLE REAL_C_JSON [window]
Shares with the pipeline: the table, sigma_C, the model definitions and the stored theta of P and Q.  Exit 1 on a miss (> 1e-6 relative in LOO,
> 1e-8 absolute in the prediction at D 3.02 / 3.01 / 3)."""
import csv
import json
import sys

import mpmath as mp

mp.mp.dps = 60
table, realc = sys.argv[1:3]
w = sys.argv[3] if len(sys.argv) > 3 else "0.05"
W = mp.mpf(w)
rows = sorted((r for r in csv.DictReader(open(table)) if float(r["D"]) - 3.0 <= float(w) + 1e-12), key=lambda r: float(r["D"]))
# eps exactly from the double D (the solves' D), in mp
eps = [mp.mpf(float(r["D"])) - 3 for r in rows]
y = [mp.mpf(r["Delta"]) for r in rows]
sg = [mp.mpf(r["sigma_C"]) for r in rows]
rec = json.load(open(realc))[w]
table_loo = {(t["fam"], t["K"], t.get("j")): t for t in rec["table"]}


def design(fam, K, j, th):
    def col(e):
        x = e / W
        if fam == "F":
            return [x ** (mp.mpf(k) / 2) for k in range(K + 1)]
        if fam == "L":
            return [x ** (mp.mpf(k) / 2) for k in range(K + 1)] + [x ** (mp.mpf(j) / 2) * mp.log(x)]
        if fam == "P":
            return [x ** (th + k) for k in range(K + 1)]
        if fam == "Q":
            return [mp.mpf(1)] + [x ** (th + k) for k in range(K + 1)]
    return col


def wls(A, b, s, skip=None):
    idx = [i for i in range(len(b)) if i != skip]
    Aw = mp.matrix([[A[i][k] / s[i] for k in range(len(A[0]))] for i in idx])
    bw = mp.matrix([b[i] / s[i] for i in idx])
    # column scaling for the normal equations (60 digits cover the conditioning)
    return mp.lu_solve(Aw.T * Aw, Aw.T * bw)


bad = 0
for fam, K, j in [(b["fam"], b["K"], b.get("j")) for b in (rec["best"][f] for f in ("F", "L", "P", "Q"))]:
    th = mp.mpf(rec["best"][fam]["theta"]) if fam in "PQ" else None
    col = design(fam, K, j, th)
    A = [col(e) for e in eps]
    c = wls(A, y, sg)
    loo = []
    for i in range(len(y)):
        ci = wls(A, y, sg, skip=i)
        pred = sum(A[i][k] * ci[k] for k in range(len(ci)))
        loo.append(((y[i] - pred) / sg[i]) ** 2)
    loo = sum(loo) / len(loo)
    # predictions at D 3.02, 3.01, 3 (P: eps^p, Q: constant + eps^q)
    out = {}
    for D in ("3.02", "3.01", "3.0"):
        e = mp.mpf(D) - 3
        if e == 0:
            v = c[0] if fam in ("F", "L", "Q") else mp.mpf(0)
        else:
            v = sum(a * b for a, b in zip(col(e), c))
        out[D] = v
    # floor: the pipeline solves the float64-rounded design; perturb each exact design entry by a relative rounding step (+-2^-53) and refit
    import random
    floor_loo, floor_pred = [], []
    for seed in (1, 2, 3):
        rr = random.Random(seed)
        Ap = [[a * (1 + mp.mpf(rr.uniform(-1, 1)) * mp.mpf(2) ** -53) for a in row] for row in A]
        cp = wls(Ap, y, sg)
        l2 = []
        for i in range(len(y)):
            ci = wls(Ap, y, sg, skip=i)
            l2.append(((y[i] - sum(Ap[i][k] * ci[k] for k in range(len(ci)))) / sg[i]) ** 2)
        floor_loo.append(abs(float(sum(l2) / len(l2) / loo) - 1))
        def ev(c_, D):
            e = mp.mpf(D) - 3
            if e == 0:
                return c_[0] if fam in ("F", "L", "Q") else mp.mpf(0)
            return sum(a * b for a, b in zip(col(e), c_))
        floor_pred.append(max(abs(float(ev(cp, D) - out[D])) for D in ("3.02", "3.01", "3.0")))
    ref = table_loo[(fam, K, j)]["loo"]
    rel = abs(float(loo) - ref) / ref
    refp = rec["pred"][fam]
    dp = {D: abs(float(out[D]) - refp[D]) for D in out}
    ok = rel < 1e-6 and max(dp.values()) < 1e-8          # registered (CRITERIA.md style): LOO 1e-6 relative, predictions 1e-8
    fl, fp = max(floor_loo), max(floor_pred)
    ok_floor = rel <= 3 * fl and max(dp.values()) <= 3 * fp   # post hoc: within 3x the effect of one rounding of the design
    bad += not ok
    badfloor = globals().get("badfloor", 0) + (not ok_floor); globals()["badfloor"] = badfloor
    print(f"{fam} K {K} j {j} theta {'-' if th is None else format(float(th), '.6g')}: LOO mp {float(loo):.8g} pipeline hat-LOO {ref:.8g} rel {rel:.1e}; "
          f"pred 3.02 {float(out['3.02']):.9f} 3.01 {float(out['3.01']):.9f} 3 {float(out['3.0']):.6f}; max |diff pred| {max(dp.values()):.1e}  {'PASS' if ok else 'FAIL'}\n    design rounded by 2^-53 (3 seeds): LOO moves {fl:.1e}, predictions at 3.02/3.01/3 move {fp:.1e}; pipeline difference within 3x of that: {'PASS' if ok_floor else 'FAIL'}")
print("failures against the registered tolerances:", bad, "; failures against the rounding floor (post hoc):", globals().get("badfloor", 0))
sys.exit(1 if bad else 0)
