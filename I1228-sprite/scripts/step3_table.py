#!/usr/bin/env python3
"""step 3 tables from step2.json: A7-only and LOO-3 misses at K 48 and K 56, the A7 spread at each new D, and the ratio of the K 48 miss to the spread"""
import json
import sys

from mpmath import mp, mpf

mp.dps = 40
j = json.load(open(sys.argv[1]))
rows = {r["D"]: r for r in j["new_rows"]}
print("| D | err_sum | A7 K56-K48 at D | A7-only K48 miss (err_sum) | A7-only K56 miss (err_sum) | K48 miss / (K48-K56) | LOO-3 K48 miss (err_sum) [z] | LOO-3 K56 miss (err_sum) [z] |")
print("|---|---|---|---|---|---|---|---|")
for D in sorted(rows, key=float, reverse=True):
    e = rows[D]["err_sum"]
    a48, a56 = j["loo"]["K48"]["A7_only"][D], j["loo"]["K56"]["A7_only"][D]
    l48, l56 = j["loo"]["K48"]["LOO3"][D], j["loo"]["K56"]["LOO3"][D]
    spread = mpf(a56["pred"]) - mpf(a48["pred"])                        # K56 - K48 at D from the A7 fit (25-digit strings)
    ratio = a48["miss"] / float(mpf(a48["pred"]) - mpf(a56["pred"]))
    print(f"| {D} | {e:.3e} | {float(spread):+.3e} | {a48['miss']:+.3e} ({a48['miss_err_sum']:+.2f}) | {a56['miss']:+.3e} ({a56['miss_err_sum']:+.2f}) | {ratio:.2f} | "
          f"{l48['miss']:+.3e} ({l48['miss_err_sum']:+.2f}) [{l48['z']:+.2f}] | {l56['miss']:+.3e} ({l56['miss_err_sum']:+.2f}) [{l56['z']:+.2f}] |")
