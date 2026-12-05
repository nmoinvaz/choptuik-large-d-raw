#!/usr/bin/env python3
"""K 48 and K 56 (Amendment 7, every row) at D 180.0 and 100.0, and the ratio r = (direct - K48)/(K56 - K48) of the three
scored solves. D parsed from its decimal string."""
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
scored = [("187.5", "1.698455386500742255428141775780489119411", "4.66e-20"),
          ("179.5", "1.700852723883173478566077830762556148487", "1.203e-20"),
          ("150.0", "1.711867026613914795203556500270791869725", "3.35e-20")]
print("| D | direct - K48 | K56 - K48 | r | direct - K56 in err_sum |")
for Ds, v, e in scored:
    a, b = f(48, Ds), f(56, Ds); d = mpf(v) - a
    print(f"| {Ds} | {mp.nstr(d, 4)} | {mp.nstr(b - a, 4)} | {mp.nstr(d / (b - a), 4)} | {mp.nstr((mpf(v) - b) / mpf(e), 3)} |")
print()
for Ds in ("180.0", "100.0"):
    a, b = f(48, Ds), f(56, Ds)
    lo, hi = a + mpf("1.05") * (b - a), a + mpf("1.30") * (b - a)
    print(f"D {Ds}: K48 {mp.nstr(a, 28)}  K56 {mp.nstr(b, 28)}  K56-K48 {mp.nstr(b - a, 4)}")
    print(f"   r in [1.05, 1.30]: Delta in [{mp.nstr(min(lo, hi), 28)}, {mp.nstr(max(lo, hi), 28)}]")
