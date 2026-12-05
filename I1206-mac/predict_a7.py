#!/usr/bin/env python3
"""Predictions of the Amendment 7 fits (K 48 and K 56, n_s -18.2, every row) at D the solves have not reached, written before
their results: Delta, the K 56 - K 48 difference (a spread over fit choices, not a bound) and the table's chain_fit value.

    predict_a7.py FINAL_DIR MAIN_CHECKOUT
"""
import csv, json, os, sys
from mpmath import chebyt, mp, mpf, sqrt
mp.dps = 60
F, MAIN = sys.argv[1], sys.argv[2]
tab = {r["D"]: r for r in csv.DictReader(open(os.path.join(MAIN, "hp", "data", "delta_all.csv")))}
fits = {}
for K in (48, 56):
    j = json.load(open(os.path.join(F, f"formula_cut_refit_ns-18.2_K{K}_a7.json")))
    fits[K] = ([mpf(v) for v in j["c"]], mpf(j["n_s_exact"]))
def f(K, Ds):
    c, ns = fits[K]
    u = (2 * (mpf(Ds) - 2) - (1 + ns)) / (1 - ns); z = u - sqrt(u * u - 1)
    return sum(ck * chebyt(k, 2 * z - 1) for k, ck in enumerate(c))
print("| D | K 48 | K 56 - K 48 | table (kind, err) | K 48 - table |")
print("|---|---|---|---|---|")
for Ds in ("187.5", "179.5", "150.0", "100.0"):
    a, b = f(48, Ds), f(56, Ds)
    r = tab.get(Ds)
    t = f"{r['Delta'][:22]} ({r['kind']}, {r['err']})" if r else "none"
    d = mp.nstr(a - mpf(r["Delta"]), 3) if r else "-"
    print(f"| {Ds} | {mp.nstr(a, 25)} | {mp.nstr(b - a, 3)} | {t} | {d} |")
