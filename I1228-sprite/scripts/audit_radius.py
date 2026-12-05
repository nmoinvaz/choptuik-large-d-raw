#!/usr/bin/env python3
"""audit of the 256-bit solves behind steps 2-4: the radius of the ball solution (the midpoint is only meaningful if it is small; see diag_solve512.out) for the A7 fit,
the fit with the four rows, baseline B, and 40 random sets of synthetic rows, at K 48 and K 56. Rule written before the run: max radius at most 1e-30."""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flint import arb, ctx  # noqa: E402

import fitlib as L  # noqa: E402

rows = L.load_a7_rows()
new_idx = []
for Ds, Dl, sig, path in L.new_direct_records():
    new_idx.append(len(rows))
    rows.append(L.make_row(Ds, Dl, sig, "direct", path, "new"))
cand_idx = []
for k in range(74, 216):
    rows.append(L.synth_row(f"{k}.0", 5e-20, "cand"))
    cand_idx.append(len(rows) - 1)
rng = random.Random(1228)
worst = {}
for K in (48, 56):
    B = L.Base(rows, K, 256)
    sets = [[], list(new_idx)]
    for _ in range(40):
        sets.append(list(new_idx) + rng.sample(cand_idx, rng.choice([1, 2, 3, 4, 5])))
    c_new = B.solve(add=[B.item(j) for j in new_idx])[0]
    mx = 0.0
    for s in sets:
        items = [B.item(j) for j in new_idx if j in s] + [B.item(i, B.value(c_new, B.T[i]).mid()) for i in s if i in cand_idx]
        N, g = B.system(add=items)
        ctx.prec = 256
        c = N.solve(g)
        mx = max(mx, max(float(c[i, 0].rad()) for i in range(K + 1)))
    worst[K] = mx
    print(f"K {K}: {len(sets)} systems, max radius of the ball solution {mx:.2e} (rule: at most 1e-30) -> {'OK' if mx <= 1e-30 else 'NOT OK'}", flush=True)
