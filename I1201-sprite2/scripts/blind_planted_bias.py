#!/usr/bin/env python3
"""R3 extra (labelled as such in the report): the stored F fit's miss at each new D against the planted refit's bias and sd at that D.

On mm5's own table (the rows the stored fit saw, raw I1201-mm5/tables/delta_table_added.csv): the F family's best fit of window 0.05, model C,
is the plant (control: it must equal the stored real_C.json's F to 1e-9 at the new D); 100 noise draws (seed 9000, part2.extra_point's),
the F family refit by LOO on each, evaluated at the new D.  planted bias = mean(refit) - plant; sd = std(refit).
   blind_planted_bias.py MM5_TABLE MM5_REAL_C_JSON BLIND_JSON OUT.json
"""
import json
import os
import sys

import numpy as np

table, realc, blind, out = sys.argv[1:5]
os.environ["LOWD_TABLE"] = table
sys.path.insert(0, os.path.expanduser("~/w1201b/solver/lowd_law"))
sys.argv = [sys.argv[0]]
import part2  # noqa: E402

W = 0.05
eps, y, sig = part2.load(W, "C")
best = part2.best_by_family(part2.analyze(eps, y, sig, W, "dd", "hat", fams=("F",)))["F"]
stored = json.load(open(realc))["0.05"]["best"]["F"]
bl = json.load(open(blind))
Dn = np.array([r["D"] for r in bl])
en = Dn - 3.0
plant = part2.predict(best, en, W)
chk = np.max(np.abs(plant - part2.predict(stored, en, W)))
print(f"n {len(eps)} rows, best F K {best['K']} (stored K {stored['K']}); max |my F - stored F| at the new D: {chk:.2e} (must be <= 1e-9)")
yb = part2.predict(best, eps, W)
rng = np.random.default_rng(9000)
pr = []
for _ in range(100):
    yy = yb + sig * rng.standard_normal(len(eps))
    bb = part2.best_by_family(part2.analyze(eps, yy, sig, W, "f64", "hat", fams=("F",)))
    pr.append(part2.predict(bb["F"], en, W))
pr = np.array(pr)
bias, sd = pr.mean(0) - plant, pr.std(0)
obs = np.array([r["fam"]["F"]["diff"] for r in bl])   # stored F - measured
meas = np.array([r["Delta"] for r in bl])
print("D        stored F - meas   planted bias    planted sd   (obs-bias)/sd   obs/bias")
rows = []
for i, D in enumerate(Dn):
    z = (obs[i] - bias[i]) / sd[i]
    print(f"{D:<8} {obs[i]:+.3e}      {bias[i]:+.3e}   {sd[i]:.2e}     {z:+8.2f}     {obs[i] / bias[i]:.3f}")
    rows.append(dict(D=float(D), obs=float(obs[i]), bias=float(bias[i]), sd=float(sd[i]), z=float(z)))
json.dump(dict(n=len(eps), K=best["K"], check=float(chk), rows=rows), open(out, "w"), indent=1)
sys.exit(0 if chk <= 1e-9 else 1)
