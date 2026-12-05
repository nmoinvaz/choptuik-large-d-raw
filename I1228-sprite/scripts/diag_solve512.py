#!/usr/bin/env python3
"""the K 48 normal-equations solve at 512 bits returned junk with no exception: radii of the ball solution, and the other algorithms of arb_mat.solve"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flint import arb, arb_mat, ctx  # noqa: E402

import fitlib as L  # noqa: E402

rows = L.load_a7_rows()
for bits in (256, 512):
    B = L.Base(rows, 48, bits)
    N, g = B.system()
    ctx.prec = bits
    for alg in (None, "lu", "precond", "approx"):
        try:
            c = N.solve(g) if alg is None else N.solve(g, algorithm=alg)
        except Exception as e:  # noqa: BLE001
            print(f"bits {bits} alg {alg}: {type(e).__name__} {e}")
            continue
        rad = max(float(c[i, 0].rad()) for i in range(49))
        cm = L.mid_mat(c, 49, 1)
        r = N * cm - g
        rn = max(float(abs(r[i, 0].mid())) for i in range(49))
        gn = max(float(abs(g[i, 0].mid())) for i in range(49))
        print(f"bits {bits} alg {alg}: max radius of the solution {rad:.2e}; |c|max {max(float(abs(c[i, 0].mid())) for i in range(49)):.3e}; |N c_mid - g|/|g| {rn / gn:.2e}")
