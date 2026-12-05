#!/usr/bin/env python3
"""is the rank-1 vs rebuild coefficient gap the 256-bit fit's own noise? rebuild at 256 vs rebuild at 1024 bits (same rows), and rank-1 at 256 vs 1024"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flint import ctx  # noqa: E402

import fitlib as L  # noqa: E402

R = L.R
rows = L.load_a7_rows()
new_idx = []
for Ds, Dl, sig, path in L.new_direct_records():
    new_idx.append(len(rows))
    rows.append(L.make_row(Ds, Dl, sig, "direct", path, "new"))
for K in (48, 56):
    cs = {}
    for bits in (256, 1024):
        B = L.Base(rows, K, bits)
        sy = R.System(rows, B.T, B.use + new_idx, K, bits)
        cf = sy.solve()
        c1, _, _ = B.solve(add=[B.item(i) for i in new_idx])
        cs[bits] = (cf, c1)
    ctx.prec = 2048
    mx = lambda a, b: max(float(abs(x - y)) for x, y in zip(a, b))  # noqa: E731
    print(f"K {K}: rebuild 256 vs rebuild 1024: {mx(cs[256][0], cs[1024][0]):.3e}; rank-1 256 vs rank-1 1024: {mx(cs[256][1], cs[1024][1]):.3e}; "
          f"rank-1 256 vs rebuild 256: {mx(cs[256][0], cs[256][1]):.3e}; rank-1 1024 vs rebuild 1024: {mx(cs[1024][0], cs[1024][1]):.3e}")
