"""The seven forms' predictions below D 3.009 from fits on the table of 2026-12-17 only (reading m384, e <= 0.1), before
any stretched row but W56 is read.   python3 frozen_pred.py CHECKOUT"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.join(sys.argv[1], "solver"))
import lowD_beta_forms as B
B.ACTIVE.extend(B.POSTHOC)
d = B.load(); sg = B.sigma_est(d)
print(f"sigma {sg:.4e}")
es = [0.00696875, 0.00771875, 0.0088125, 0.00915625]
print("form   " + "  ".join(f"y({3 + e:.8g})".ljust(20) for e in es))
for reading in ("m384", "hi"):
    rows = d.reading(reading); w = np.zeros_like(d.e); w[rows] = B.weights(d.x[rows]); d.unit = np.full_like(d.e, sg)
    idx = rows[d.e[rows] <= 0.1 + B.TOL]
    print(reading, len(idx), "rows from D", 3 + d.e[idx].min())
    for f in B.ACTIVE:
        r = B.fit(d, f, idx, w)
        print(f"  {f:4s} " + "  ".join(f"{B.predict(r, e)[0]:.6f} +- {B.pred_std(r, e)[0]:.1e}" for e in es))
