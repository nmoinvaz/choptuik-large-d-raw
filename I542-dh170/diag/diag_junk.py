#!/usr/bin/env python3
"""#542: is the dd-smallest singular direction of S(lam) one lam-independent junk vector?

Per lam (cached or built dd matrix, M 48 kf 23 D 55.0351): 6 inverse-iteration steps from one fixed random start,
sigma = |S y| / |y| per step, m1/m2/k* of the last iterate, and the cosine of the last iterate to the one at lam_phys.
"""
import json
import math
import os
import sys
import time

import numpy as np

sys.path.insert(0, "/home/nathan/Source/i542_code")
import inst542dd as D  # noqa: E402
import inst542 as I  # noqa: E402
import multidouble as md  # noqa: E402

log = lambda *a: print(time.strftime("%H:%M:%S", time.gmtime()), *a, flush=True)
spec = json.load(open("/home/nathan/Source/i542_code/spec_D55_pilot.json"))
M = 48
base = D.RealDD(spec["states"]["48"], 23, M, os.path.expanduser(spec.get("cache", "~/Source/i542_cache")), 8, log=log, fmax=1e-15)
n = base.N
lam_phys = complex(2.0476841277121482, -6.245004513516506e-17)
lams = [lam_phys, 1.7 + 0j, complex(1.8303967397086711, -0.006914103820837757), 2.047784 + 0j, 1 + 1j, 0.5 + 2j, 3 + 0j]
start = np.random.default_rng(11).standard_normal(2 * n)
res = {}
for lam in lams:
    t0 = time.time()
    Ah, Al = D.block(tuple(base.build(lam)))
    vh, vl = start.copy(), np.zeros(2 * n)
    sigs = []
    for k in range(6):
        xh, xl = md.dd_solve(Ah, Al, vh, vl)
        sc = 2.0 ** (-round(math.log2(float(np.linalg.norm(xh)))))
        vh, vl = xh * sc, xl * sc
        rh, rl = md.dd_matvec(Ah, Al, vh, vl)
        sigs.append(float(np.linalg.norm(rh + rl) / np.linalg.norm(vh)))
    y = D.tocomplex(vh, n)
    y = y / np.linalg.norm(y)
    res[lam] = y
    m = I.measures(y, M, 23)
    cs = abs(np.vdot(y, res[lam_phys]))
    log(f"lam {lam:.10f}: sigma per step {' '.join(f'{s:.1e}' for s in sigs)}; m1 {m['m1']:.3f} m2 {m['m2']:.1e} k* {m['kstar']}; "
        f"|cos| to the vector at lam_phys {cs:.6f}  ({time.time() - t0:.0f} s)")
log("done")
