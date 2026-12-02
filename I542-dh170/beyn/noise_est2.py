#!/usr/bin/env python3
"""#542: is the second difference of the mode-matrix build noise or curvature? Steps h = 2^-56, 2^-55, 2^-54 at lam = 0.

Curvature h^2 S'' grows 4x per doubling of h; build noise does not grow. Reuses the cached builds of noise_est.py.
"""
import json, math, os, sys, time
import numpy as np
sys.path.insert(0, "/home/nathan/Source/i542_code")
import inst542dd as D  # noqa: E402
import inst542 as I  # noqa: E402

log = lambda *a: print(time.strftime("%H:%M:%S", time.gmtime()), *a, flush=True)
spec = json.load(open("/home/nathan/Source/i542_code/spec_D55_pilot.json"))
M = 48
base = D.RealDD(spec["states"]["48"], 23, M, "/home/nathan/Source/i542_beyn_cache", 8, log=log, fmax=1e-15)
sc = base.Dr[:, None] * base.Dc[None, :]
B0 = base.build(0j)
out = []
for e in (56, 55, 54):
    h = 2.0 ** -e
    t = time.time()
    Bp, Bm = base.build(complex(h)), base.build(complex(-h))
    f = lambda B: tuple(a * sc for a in B)
    Sp, S0, Sm = f(Bp), f(B0), f(Bm)
    d2 = D.cdd_sub(D.cdd_sub(Sp, S0), D.cdd_sub(S0, Sm))
    v = np.hypot(d2[0] + d2[1], d2[2] + d2[3])
    d1 = D.cdd_sub(Sp, S0)
    f1 = float(np.linalg.norm(np.hypot(d1[0] + d1[1], d1[2] + d1[3])))
    fr = float(np.linalg.norm(v))
    out.append(dict(e=e, h=h, first=f1, second=fr))
    log(f"h = 2^-{e}: |S(h) - S(0)|_F {f1:.3e}, second difference {fr:.3e} ({time.time() - t:.0f} s)")
log(f"ratio second(2^-55)/second(2^-56) {out[1]['second'] / out[0]['second']:.2f}, second(2^-54)/second(2^-56) {out[2]['second'] / out[0]['second']:.2f} "
    f"(curvature predicts 4 and 16, noise predicts about 1)")
json.dump(out, open("noise_est2.json", "w"), indent=1)
log("done")
