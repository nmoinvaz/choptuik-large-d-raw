import sys, json
sys.path.insert(0, "/home/nathan/Source/choptuik-89hb/solver/inner_conv")
import numpy as np, far_weighted as fw
fl = fw.Fields("/home/nathan/Source/out-89hb/c/c90_73_90_100.npz", 0.04, 130, 90)
print("res", fl.res, "L", fl.L)
sg = np.arange(0.0, 0.62, 0.02)
for J0 in (90.0, 45.0):
    ops = np.array([fw.bound_high(fl, 90, 2.0, J0, sigma=g, kind="H", jh=0)["Op"] for g in sg])
    print("J0", J0, "Op_sigma", dict(zip(np.round(sg[::3], 2).tolist(), np.round(ops[::3], 3).tolist())))
    for dag in (8.9e7,):
        for k in (25, 40, 55, 70, 85, 100):
            v = dag * np.sqrt(2) * ops * np.exp(-sg * k); i = int(v.argmin()); print(f"  k {k}: bQ {v[i]:.3g} at sigma {sg[i]:.2f}")
