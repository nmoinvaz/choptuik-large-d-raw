#!/usr/bin/env python3
"""#1206: win2's full solve at D 74 (raw I1220-win2/D74.0_chain 51b58cd01) against A7 (main's allrows JSONs) and A8 (a8/), K 48 and 56.
    score_74.py MAIN_CHECKOUT"""
import json, os, sys
from mpmath import chebyt, mp, mpf, sqrt
mp.dps = 60
MAIN = sys.argv[1]
def load(p):
    j = json.load(open(p))
    return [mpf(v) for v in j["c"]], mpf(j["n_s_exact"])
def f(fit, Ds):
    c, ns = fit
    u = (2 * (mpf(Ds) - 2) - (1 + ns)) / (1 - ns); z = u - sqrt(u * u - 1)
    return sum(ck * chebyt(k, 2 * z - 1) for k, ck in enumerate(c))
fits = {"A7": {K: load(os.path.join(MAIN, "hp", "data", f"formula_cut_refit_ns-18.2_K{K}_allrows.json")) for K in (48, 56)},
        "A8": {K: load(os.path.join("a8", f"formula_cut_refit_ns-18.2_K{K}_a8.json")) for K in (48, 56)}}
SOLVES = {"74.0": ("1.779440997502527240753154557891680717468", 3.5444e-24)}
print("| D | fit | direct - K 48 | K 56 - K 48 | r | rule abs(r) <= 3 |")
print("|---|---|---|---|---|---|")
for Ds, (v, e) in SOLVES.items():
    for name, F in fits.items():
        a, b = f(F[48], Ds), f(F[56], Ds)
        r = (mpf(v) - a) / (b - a)
        print(f"| {Ds} | {name} | {mp.nstr(mpf(v) - a, 4)} | {mp.nstr(b - a, 3)} | {mp.nstr(r, 3)} | {'pass' if abs(r) <= 3 else 'FAIL'} |")
