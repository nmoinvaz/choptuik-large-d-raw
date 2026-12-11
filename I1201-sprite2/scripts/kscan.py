#!/usr/bin/env python3
"""Supplement (not mm5's rule): F and L past the family range K <= 8.  The best K of F is 8, the cap, in 14 of the 15 cells, and its LOO is still
falling there, so Delta(3) of the best F is not converged in K.  Here the same fits (double-double, hat LOO) for K up to --kmax; part2.fit_family
unchanged, only the K range differs.
   kscan.py TABLE WINDOW ERRMODEL --kmax 14 [--out k.json]"""
import argparse
import json
import os
import sys

a = argparse.ArgumentParser()
a.add_argument("table")
a.add_argument("window", type=float)
a.add_argument("errmodel")
a.add_argument("--kmax", type=int, default=14)
a.add_argument("--out")
o = a.parse_args()
os.environ["LOWD_TABLE"] = o.table
sys.path.insert(0, os.path.expanduser("~/w1201b/solver/lowd_law"))
sys.argv = [sys.argv[0]]
import numpy as np  # noqa: E402
import part2  # noqa: E402

eps, y, sig = part2.load(o.window, o.errmodel)
print(f"window {o.window} {o.errmodel}: n {len(eps)}")
out = []
for fam, js in (("F", [None]), ("L", [1, 2, 3, 4])):
    for j in js:
        for K in range(2, o.kmax + 1):
            r = part2.fit_family(fam, K, j, eps, y, sig, o.window, "dd", "hat")
            if r is None:
                print(f"  {fam} j {j} K {K}: refused or no degrees of freedom")
                continue
            p = lambda D: float(part2.predict(r, np.array([D - 3.0]), o.window)[0])
            rec = dict(fam=fam, K=K, j=j, loo=r["loo"], chi2=r["chi2"], cond=r["cond"], pred={str(D): p(D) for D in (3.02, 3.01, 3.0)})
            out.append(rec)
            print(f"  {fam} j {j} K {K:2d}: LOO {r['loo']:12.5g}  chi2 {r['chi2']:12.5g}  cond {r['cond']:.2e}  D3.01 {rec['pred']['3.01']:.6f}  D3 {rec['pred']['3.0']:.5f}", flush=True)
if o.out:
    json.dump(out, open(o.out, "w"), indent=1)
