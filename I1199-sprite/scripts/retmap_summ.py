"""Summary of a return-map JSON: python retmap_summ.py KEY [KEY..]"""
import json
import sys

import numpy as np

for key in sys.argv[1:]:
    r = json.load(open("/home/sprite/out1199/results/rm_%s.json" % key))
    print("== %s (omega %.4f; mean(c-x) min over band %.4f; min(c-x) band %.3e)" % (key, r["omega"], r["mean_c_minus_x_min_band"], r["min_c_minus_x_band"]))
    for name in ("val", "glob"):
        xs = np.array(r["x_" + name])
        P = np.array(r["P_" + name], dtype=float)  # (dir, phase, x0, per)
        for a, dn in enumerate(("forward", "backward")):
            for pi_, pn in enumerate(("pi", "2pi")):
                Q = P[a, :, :, pi_]  # (phase, x0)
                fin = np.isfinite(Q)
                nfin = fin.sum(axis=1)
                with np.errstate(all="ignore"):
                    mn = np.nanmin(np.abs(Q), axis=1) if fin.any() else np.full(Q.shape[0], np.nan)
                    sgn = (np.sign(Q[fin]) if fin.any() else np.array([0]))
                print("  %-4s %-8s per %-3s: finite %3d/%d  min|P| by phase %s  argmin x0 %s  signs %s" % (
                    name, dn, pn, fin.sum(), Q.size, ["%.4f" % v for v in mn], ["%.4f" % (xs[np.nanargmin(np.abs(np.where(fin[b], Q[b], np.nan)))] if fin[b].any() else np.nan) for b in range(Q.shape[0])],
                    sorted(set(np.sign(Q[fin]).tolist())) if fin.any() else []))
