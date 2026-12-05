#!/usr/bin/env python3
"""K 48 and K 56 (Amendment 7, every row) at the D of dh610's M 320 march below 3.030, written before the solves.
D parsed from its decimal string."""
import json, os, sys
from mpmath import chebyt, mp, mpf, sqrt
mp.dps = 60
MAIN = sys.argv[1]
fits = {}
for K in (48, 56):
    j = json.load(open(os.path.join(MAIN, "hp", "data", f"formula_cut_refit_ns-18.2_K{K}_allrows.json")))
    fits[K] = ([mpf(v) for v in j["c"]], mpf(j["n_s_exact"]))
def f(K, Ds):
    c, ns = fits[K]
    u = (2 * (mpf(Ds) - 2) - (1 + ns)) / (1 - ns); z = u - sqrt(u * u - 1)
    return sum(ck * chebyt(k, 2 * z - 1) for k, ck in enumerate(c))
print("| D | K 48 | K 56 - K 48 |")
print("|---|---|---|")
for Ds in ("3.030", "3.028", "3.026", "3.024", "3.022", "3.020", "3.010"):
    a, b = f(48, Ds), f(56, Ds)
    print(f"| {Ds} | {mp.nstr(a, 16)} | {mp.nstr(b - a, 3)} |")
