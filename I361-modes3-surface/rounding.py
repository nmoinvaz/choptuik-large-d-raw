#!/usr/bin/env python3
"""rounding.py [--mutate=unscaled]: is the pass at (J, M) = (60, 31) a matter of one particular rounding?  The second solution's block
with other radial scalings t near 0.7, and with every field coefficient moved by about one unit in the last place.  Exit 0 if 0, 1, 2 are
within 1e-6 and five eigenvalues are on or right of Re = -0.1 in every variant.  --mutate=unscaled takes t = 1 and must exit 1."""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361ms2/solver/inner_conv")
mutate = "--mutate=unscaled" in sys.argv
sys.argv = [sys.argv[0]]
import mode_second as ms

J, M = 60, 31
F = ms.fld(f"{HERE}/inputs/centre_36_big.json")
om, rho = F["om"], F["rho"]


def run(F, t):
    L, jr, mu = ms.hill(ms.lam_nu(F, J, 2 * M + 4), om, J, M)
    A = ms.scaling(L, J, M, rho)[0]; del L
    d = t ** np.tile(jr, 2); A *= d[None, :]; A /= d[:, None]
    se = ms.strip_eigs(np.linalg.eigvals(A), om, -0.1)
    err = [float(np.abs(se - z).min()) for z in (0, 1, 2)]
    pair = se[np.argmin(np.abs(se - (2.207 + 1.187j)))]
    return int((se.real >= -0.1).sum()), err, pair


ok = True
variants = [(f"t = {t:g}", t, None) for t in (0.65, 0.7, 0.75, 0.8)] + [(f"t = 0.7, fields moved by 1 ulp, seed {s}", 0.7, s) for s in (1, 2, 3)]
if mutate:
    variants = [("t = 1", 1.0, None)]
for name, t, seed in variants:
    G = dict(F)
    if seed is not None:
        rng = np.random.default_rng(seed)
        for k in ("Y", "c", "W", "Z", "G"):
            G[k] = F[k] * (1 + 2.0 ** -52 * rng.choice([-1.0, 1.0], size=F[k].shape))
    n, err, pair = run(G, t)
    good = n == 5 and max(err) < 1e-6
    ok &= good
    print(f"{name}: count {n}, errors of 0, 1, 2: " + ", ".join(f"{e:.1e}" for e in err) + f", pair {pair.real:.10f}{pair.imag:+.10f}i: {'pass' if good else 'FAIL'}", flush=True)
print("PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
