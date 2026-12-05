#!/usr/bin/env python3
"""Predictions of the stored #1206 fits (K 40, K 48, n_s -18.2, exact D) at four solves none of them saw.

    predict_new.py MAIN_CHECKOUT
"""
import json
import os
import sys

from mpmath import chebyt, exp, log, mp, mpf, sqrt

mp.dps = 60
MAIN = sys.argv[1]
DATA = os.path.join(MAIN, "hp", "data")

# the registered single-M sigma model, 3 exp(a + b D), through its values at D 3.031 and 3.0325 (#1206 tilted_points.csv)
s1, s2 = mpf("4.811859e-09"), mpf("3.420250e-09")
b = (log(s2) - log(s1)) / (mpf("3.0325") - mpf("3.031"))
sig3032 = s1 * exp(b * (mpf("3.032") - mpf("3.031")))

NEW = [  # D string, Delta, sigma, sigma kind, source
    ("3.032", "2.3328944425353434", sig3032, "model3x (interpolated)", "raw I1153-macm3/m384/q384_D3.0320_M384.json"),
    ("196.0", "1.696119945010719991629185405599545172499", mpf("5.312823288729647e-20"), "err_sum",
     "raw I1177-win2/below216/D196.0/record.jsonl"),
    ("216.13125", "1.691313033268326427860391403972281625551747174460732629982445074691", mpf("5.3e-20"), "err", "delta_all.csv"),
    ("228.13125", "1.688846839837873778610112945047632363211510025871074385288425879609", mpf("5.6e-20"), "err", "delta_all.csv"),
]


def load(name):
    j = json.load(open(os.path.join(DATA, name)))
    return j["K"], [mpf(v) for v in j["c"]], mpf(j["n_s_exact"])


def formula(c, ns, Ds):
    u = (2 * (mpf(Ds) - 2) - (1 + ns)) / (1 - ns)
    z = u - sqrt(u * u - 1)
    return sum(ck * chebyt(k, 2 * z - 1) for k, ck in enumerate(c))


fits = [load("formula_cut_refit_ns-18.2_K40_exactD.json"), load("formula_cut_refit_ns-18.2_K48_exactD.json")]
print("| D | value | sigma (kind) | " + " | ".join(f"K {K}: formula - value, z" for K, _, _ in fits) + " |")
print("|---|---|---|" + "---|" * len(fits))
for Ds, v, s, kind, src in NEW:
    cells = []
    for K, c, ns in fits:
        r = formula(c, ns, Ds) - mpf(v)
        cells.append(f"{mp.nstr(r, 3)}, {mp.nstr(r / s, 3)}")
    print(f"| {Ds} | {v[:20]} | {mp.nstr(s, 3)} ({kind}) | " + " | ".join(cells) + " |")
