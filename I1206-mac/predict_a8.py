#!/usr/bin/env python3
"""K 48 and K 56 of Amendment 8 (every row, the seven full solves of D 100 to 206 included) beside Amendment 7's, at the D of
win2's next full solves (125, 80) and of the M 320/384 runs below 3.030, written before those solves end. D from its decimal string.
    python3 predict_a8.py <main checkout> <a8 folder> [D ...]"""
import json, os, sys
from mpmath import chebyt, mp, mpf, sqrt
mp.dps = 60
MAIN, A8 = sys.argv[1], sys.argv[2]
fits = {}
for K in (48, 56):
    for tag, p in (("a7", os.path.join(MAIN, "hp", "data", f"formula_cut_refit_ns-18.2_K{K}_allrows.json")),
                   ("a8", os.path.join(A8, f"formula_cut_refit_ns-18.2_K{K}_a8.json"))):
        j = json.load(open(p))
        fits[tag, K] = ([mpf(v) for v in j["c"]], mpf(j["n_s_exact"]))
def f(tag, K, Ds):
    c, ns = fits[tag, K]
    u = (2 * (mpf(Ds) - 2) - (1 + ns)) / (1 - ns); z = u - sqrt(u * u - 1)
    return sum(ck * chebyt(k, 2 * z - 1) for k, ck in enumerate(c))
print("| D | A8 K 48 | A8 K 56 - K 48 | A8 K 48 - A7 K 48 |")
print("|---|---|---|---|")
for Ds in (sys.argv[3:] or ("125", "80", "3.030", "3.026", "3.024")):
    a, b, a7 = f("a8", 48, Ds), f("a8", 56, Ds), f("a7", 48, Ds)
    print(f"| {Ds} | {mp.nstr(a, 28)} | {mp.nstr(b - a, 3)} | {mp.nstr(a - a7, 3)} |")
