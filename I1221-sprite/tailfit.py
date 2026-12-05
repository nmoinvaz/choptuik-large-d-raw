#!/usr/bin/env python3
"""#1221: fits of the M 48 tail's shift T(D) (the rules are in REPORT.md section 0, written before any fit).

Library (this file) + runner:
    nice -n 10 ~/venv/bin/python -I tailfit.py planted OUT.json [--seeds=40]       planted truth, every scenario
    nice -n 10 ~/venv/bin/python -I tailfit.py real PLANTED.json OUT.json          real rows: LOO, extrapolation matrix, targets
    nice -n 10 ~/venv/bin/python -I tailfit.py controls PLANTED.json OUT.json      the controls (tight, sign, mutate)

All arithmetic is mpmath at 60 digits; the candidates are unweighted least squares on a centered and scaled variable.
T is carried in units of 1e-16. D is parsed from its decimal string.
"""
import csv
import json
import math
import os
import sys
from decimal import Decimal
from fractions import Fraction

import mpmath as mp
import numpy as np

mp.mp.dps = 60
HERE = os.path.dirname(os.path.abspath(__file__))
U = mp.mpf("1e-16")
CANDS = [("poly", c, K) for c in (0, 1, 2) for K in (3, 4, 5, 6)] + [("logpow", 0, K) for K in (2, 3, 4)]
TARGETS = ["187.5", "179.5", "150"]
CELL_DC = ["206", "216.13125", "228.13125", "245.6366177558899", "253.06821491606533"]


def mpd(s):
    """exact decimal string -> mpf at 60 digits"""
    f = Fraction(Decimal(s))
    return mp.mpf(f.numerator) / mp.mpf(f.denominator)


def load_rows(path=None):
    path = path or os.path.join(HERE, "tail_rows.csv")
    rows = []
    with open(path) as fh:
        for r in csv.DictReader(fh):
            rows.append(dict(D_str=r["D_str"], D=mpd(r["D_str"]), T=mpd(r["T_exact"]) / U, err_sum=float(r["err_sum"]),
                             folder=r["folder"]))
    rows.sort(key=lambda r: r["D"])
    return rows


def variable(cand, D):
    kind, c, K = cand
    return 1 / (D - c) if kind == "poly" else mp.log(D)


_W = {}


def weights(Dfit, cand, Dt):
    """w with prediction(Dt) = sum w_i g(y_i), g = id (poly) or ln(-y) (logpow); unweighted LS of degree K on the scaled variable"""
    key = (tuple(Dfit), cand, Dt)
    if key in _W:
        return _W[key]
    kind, c, K = cand
    v = [variable(cand, d) for d in Dfit]
    lo, hi = min(v), max(v)
    v0, hw = (lo + hi) / 2, (hi - lo) / 2
    A = mp.matrix(len(v), K + 1)
    for i, vi in enumerate(v):
        t = (vi - v0) / hw
        for j in range(K + 1):
            A[i, j] = t ** j
    tt = (variable(cand, Dt) - v0) / hw
    phi = mp.matrix([tt ** j for j in range(K + 1)])
    sol = mp.lu_solve(A.T * A, phi)
    w = [sum(A[i, j] * sol[j] for j in range(K + 1)) for i in range(len(v))]
    _W[key] = w
    return w


def predict(Dfit, y, sig, Dt, cands=CANDS):
    """y, sig: lists of mpf (T in 1e-16 units, y < 0). Returns dict(vals, central, h, s, ...)"""
    n = len(Dfit)
    vals = []
    for cand in cands:
        kind, c, K = cand
        if n < K + 3:
            continue
        w = weights(Dfit, cand, Dt)
        if kind == "poly":
            val = mp.fsum(wi * yi for wi, yi in zip(w, y))
        else:
            val = -mp.exp(mp.fsum(wi * mp.log(-yi) for wi, yi in zip(w, y)))
        vals.append((val, cand, w))
    vals.sort(key=lambda t: t[0])
    cen = vals[(len(vals) - 1) // 2]
    h = (vals[-1][0] - vals[0][0]) / 2
    val, cand, w = cen
    if cand[0] == "poly":
        s = mp.sqrt(mp.fsum((wi * si) ** 2 for wi, si in zip(w, sig)))
    else:
        s = abs(val) * mp.sqrt(mp.fsum((wi * si / abs(yi)) ** 2 for wi, si, yi in zip(w, sig, y)))
    return dict(value=val, central=cand, h=h, s=s, n_cand=len(vals), vals=[v[0] for v in vals],
                lo=vals[0][0], hi=vals[-1][0])


def scenarios(rows):
    """(name, kind, fit indices, target D (mpf), target row index or None)"""
    n = len(rows)
    sc = []
    for t in TARGETS:
        sc.append((f"target {t}", "target", tuple(range(n)), mpd(t), None))
    for dc in CELL_DC:
        dcm = mpd(dc)
        fit = tuple(i for i in range(n) if rows[i]["D"] >= dcm - mp.mpf("1e-30"))
        for i in range(n):
            if rows[i]["D"] < dcm - mp.mpf("1e-30"):
                sc.append((f"cell Dc {dc} -> {rows[i]['D_str']}", "cell", fit, rows[i]["D"], i))
    for i in range(n):
        fit = tuple(j for j in range(n) if j != i)
        sc.append((f"loo {rows[i]['D_str']}", "loo", fit, rows[i]["D"], i))
    return sc


def run_scn(rows, scn, y, sig):
    name, kind, fit, Dt, ti = scn
    Dfit = [rows[i]["D"] for i in fit]
    return predict(Dfit, [y[i] for i in fit], [sig[i] for i in fit], Dt)


# ---- planted truths (hand-chosen; REPORT 0.3) ----
def truths():
    A = mp.mpf("-1.18") / ((mp.mpf("216") - 2) ** mp.mpf("-1.5"))
    B = mp.mpf("-1.18") / mp.exp(-mp.mpf("216") / 160)
    p1 = lambda D: A * (D - 2) ** mp.mpf("-1.5")                                     # noqa: E731
    p2 = lambda D: -(1 / D) * (mp.mpf("1.1e-14") + mp.mpf("3.1e-12") / D + mp.mpf("5e-11") / D ** 2) / U   # noqa: E731
    p3 = lambda D: B * mp.exp(-D / 160)                                              # noqa: E731
    p4 = lambda D: p1(D) * (1 - mp.mpf("2e-3") * mp.exp(-((D - 257) / 3) ** 2 / 2))  # noqa: E731
    return dict(P1=p1, P2=p2, P3=p3, P4=p4)


def planted(rows, seeds, sig_level):
    sc = scenarios(rows)
    TR = truths()
    out = {}
    for tn, f in TR.items():
        truth_row = [f(r["D"]) for r in rows]
        for scn in sc:
            name, kind, fit, Dt, ti = scn
            tv = f(Dt)
            errs, bars_h, bars_s, vals = [], [], [], []
            for sd in range(1, seeds + 1):
                rng = np.random.default_rng(sd)
                z = rng.standard_normal(len(rows))
                if sig_level == "err_sum":
                    sg = [mp.mpf(r["err_sum"]) / U for r in rows]
                else:
                    sg = [mp.mpf(sig_level) / U] * len(rows)
                y = [truth_row[i] + sg[i] * mp.mpf(float(z[i])) for i in range(len(rows))]
                p = run_scn(rows, scn, y, sg)
                errs.append(float((p["value"] - tv) * U))
                bars_h.append(float(p["h"] * U))
                bars_s.append(float(p["s"] * U))
                vals.append(float(p["value"] * U))
            out[f"{tn}|{name}"] = dict(truth=float(tv * U), err=errs, h=bars_h, s=bars_s)
    return out


def calib(rec, tn_list=("P1", "P2", "P3"), seeds=40):
    """F per scenario from planted records: seeds 1-20 -> F, seeds 21-40 -> coverage. rec = planted()[...] dict per scenario"""
    res = {}
    for key, v in rec.items():
        tn, name = key.split("|", 1)
        e = np.abs(np.array(v["err"]))
        bar = np.maximum(np.array(v["h"]), np.array(v["s"]))
        ratio = e / bar
        F = max(1.0, float(ratio[:20].max()))
        cov = float((e[20:] <= F * bar[20:]).mean())
        cov_tight = float((e[20:] <= F * bar[20:] / 10).mean())
        res[key] = dict(F=F, cover=cov, cover_tight=cov_tight, bias=float(np.mean(v["err"])), bar_med=float(np.median(bar)),
                        err_rms=float(np.sqrt(np.mean(e ** 2))), bar_ok=bool(abs(np.mean(v["err"])) < F * np.median(bar)))
    return res


def main():
    mode = sys.argv[1]
    args = {a.split("=")[0]: a.split("=")[1] for a in sys.argv[2:] if a.startswith("--") and "=" in a}
    pos = [a for a in sys.argv[2:] if not a.startswith("--")]
    rows = load_rows()
    if mode == "planted":
        seeds = int(args.get("--seeds", 40))
        out = {}
        for level in ("err_sum", "1e-25"):
            rec = planted(rows, seeds, level)
            out[level] = dict(rec=rec, cal=calib(rec))
        json.dump(out, open(pos[0], "w"))
        print("planted done:", {lv: len(out[lv]["rec"]) for lv in out})
    else:
        raise SystemExit("use real.py for the real rows")


if __name__ == "__main__":
    main()
