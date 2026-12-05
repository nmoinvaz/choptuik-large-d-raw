#!/usr/bin/env python3
"""K 64 run showed K 48 at 512 bits off by 0.4: which working precisions give the right K 48 fit? (values at D = 100 against the 256-bit value)"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flint import arb, ctx  # noqa: E402

import fitlib as L  # noqa: E402

rows = L.load_a7_rows()
g = L.synth_row("100.0", 1.0, "grid")
rows.append(g)
gi = len(rows) - 1
ref = None
for bits in (256, 384, 512, 640, 1024):
    B = L.Base(rows, 48, bits)
    c, N, cert = B.solve()
    ctx.prec = bits
    v = B.value(c, B.T[gi])
    resid = float(max(abs(x) for x in B.resid(c, B.use)))
    # N c - g residual (max abs entry, relative to |g|)
    ctx.prec = bits
    gg = B.g0
    r = N * L.arb_mat([[ck] for ck in c]) - gg
    rn = max(float(abs(r[i, 0].mid())) for i in range(49))
    gn = max(float(abs(gg[i, 0].mid())) for i in range(49))
    if ref is None:
        ref = v
    print(f"bits {bits}: certified {cert}; value at D 100 {v.str(25, radius=False)} (minus 256-bit: {float(v - ref):.3e}); max|r|/sigma {resid:.3f}; |N c - g|/|g| {rn / gn:.2e}; radius of N[0,0] {float(N[0, 0].rad()):.1e}")
