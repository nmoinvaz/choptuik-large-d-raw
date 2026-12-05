#!/usr/bin/env python3
"""diagnostics for step 2: condition of N, which coefficients differ between rank-1 and rebuild, which old rows the new rows move most"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
from flint import arb, ctx  # noqa: E402

import fitlib as L  # noqa: E402

R = L.R
rows = L.load_a7_rows()
recs = L.new_direct_records()
new_idx = []
for Ds, Dl, sig, path in recs:
    new_idx.append(len(rows))
    rows.append(L.make_row(Ds, Dl, sig, "direct", path, "new"))
for K in (48, 56):
    for bits in (256, 1024):
        B = L.Base(rows, K, bits)
        c0, N0, _ = B.solve()
        c1, N1, _ = B.solve(add=[B.item(i) for i in new_idx])
        sy = R.System(rows, B.T, B.use + new_idx, K, bits)
        cf = sy.solve()
        ctx.prec = bits
        d = [float(abs(a - b)) for a, b in zip(c1, cf)]
        Ni = B.inv(N0)
        nrm = lambda M: max(sum(abs(float(M[i, j].mid())) for j in range(K + 1)) for i in range(K + 1))  # noqa: E731
        print(f"K {K} bits {bits}: |N|inf {nrm(N0):.3e} |N^-1|inf {nrm(Ni):.3e} cond {nrm(N0) * nrm(Ni):.3e}; |c|max {max(float(abs(x)) for x in c0):.3e}; "
              f"coefficient diff rank1-rebuild: max {max(d):.3e} at k={int(np.argmax(d))}, at k=0 {d[0]:.2e}, k=K {d[-1]:.2e}; first radius check: {float(N0[0, 0].rad()):.1e}")
    if K == 48:
        B = L.Base(rows, 48, 256)
        c0, N0, _ = B.solve()
        c1, N1, _ = B.solve(add=[B.item(i) for i in new_idx])
        r0 = B.resid(c0, B.use)
        r1 = B.resid(c1, B.use)
        dr = r1 - r0
        order = np.argsort(-np.abs(dr))[:8]
        print("K 48: rows moved most by the new rows (r before -> after, in sigma):")
        for j in order:
            i = B.use[j]
            print(f"   D {rows[i].Ds:>12} group {rows[i].group:6s} role {rows[i].role} sigma {rows[i].sigma:.2e}: {r0[j]:+.3f} -> {r1[j]:+.3f}")
        order = np.argsort(-np.abs(r1))[:6]
        print("K 48 with the new rows: largest |r|/sigma:")
        for j in order:
            i = B.use[j]
            print(f"   D {rows[i].Ds:>12} group {rows[i].group:6s} role {rows[i].role} sigma {rows[i].sigma:.2e}: {r1[j]:+.3f} (before {r0[j]:+.3f})")
