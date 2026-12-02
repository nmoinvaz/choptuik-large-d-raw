#!/usr/bin/env python3
"""#542: (1) m1 and sigma per inverse-iteration step; (2) the smallest singular values of S P, P the projector off the
weak harmonics W (block 0, harmonics 14..kf, the m1 set), with f64 SVD, at lam_phys and at other lam.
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
M, KF = 48, 23
base = D.RealDD(spec["states"]["48"], KF, M, os.path.expanduser(spec.get("cache", "~/Source/i542_cache")), 8, log=log, fmax=1e-15)
n = base.N
lam_phys = complex(2.0476841277121482, -6.245004513516506e-17)

log("1. per step: sigma, m1")
for lam, seeds in ((lam_phys, (7, 11, 12)), (1.7 + 0j, (11,))):
    Ah, Al = D.block(tuple(base.build(lam)))
    first = []
    for sd in seeds:
        vh, vl = np.random.default_rng(sd).standard_normal(2 * n), np.zeros(2 * n)
        for k in range(1, 5):
            xh, xl = md.dd_solve(Ah, Al, vh, vl)
            sc = 2.0 ** (-round(math.log2(float(np.linalg.norm(xh)))))
            vh, vl = xh * sc, xl * sc
            rh, rl = md.dd_matvec(Ah, Al, vh, vl)
            y = D.tocomplex(vh, n)
            y = y / np.linalg.norm(y)
            m = I.measures(y, M, KF)
            log(f"  lam {lam:.6f} seed {sd} step {k}: sigma {np.linalg.norm(rh + rl) / np.linalg.norm(vh):.1e} m1 {m['m1']:.3e} m2 {m['m2']:.1e} k* {m['kstar']}")
            if k == 1:
                first.append(y)
    for i in range(1, len(first)):
        log(f"  lam {lam:.6f}: 1-|cos| of the step-1 vectors, seed {seeds[0]} vs {seeds[i]}: "
            f"{1 - abs(np.vdot(first[0], first[i])):.2e}")

log("2. f64 SVD of S P (W removed), smallest singular values")
W = []
for b0 in (0,):
    for k in range(14, KF + 1):
        if (k % 2 == 1) == (I.PAR[b0] == "odd"):
            c = np.zeros(M + 1, complex)
            c[k] = 1.0
            v = np.zeros(n)
            v[b0 * M:(b0 + 1) * M] = I.synth(c, M)
            W.append(v / np.linalg.norm(v))
W = np.array(W).T
log(f"  W: {W.shape[1]} real vectors (block 0, harmonics 14..{KF} of the block's parity)")
P = np.eye(n) - W @ W.T
for lam in (lam_phys, 2.047784 + 0j, 2.0476878146972655 + 0j, 1.7 + 0j, 3 + 0j, 1 + 1j):
    S = D.c128(base.model(lam).at(0j))
    sf = np.linalg.svd(S, compute_uv=False)[::-1]
    sp = np.linalg.svd(S @ P, compute_uv=False)[::-1]
    nw = W.shape[1]
    log(f"  lam {lam:.10f}: full S smallest {' '.join(f'{s:.1e}' for s in sf[:8])} | S P smallest after dropping {nw}: "
        f"{' '.join(f'{s:.1e}' for s in sp[nw:nw + 8])}")
log("done")
