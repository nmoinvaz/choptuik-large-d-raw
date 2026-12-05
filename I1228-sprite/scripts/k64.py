#!/usr/bin/env python3
"""sensitivity (not in the issue's steps): K 64 next to K 48 and K 56, with and without the four new rows, K 48 and K 56 at 256 bits and K 64 at 512 and 1024 bits (at 512 bits arb_mat.solve returns a wrong midpoint for K 48 without an exception: step2/diag_solve512.out).
Rule written before the run: K 64's grid values at 512 and 1024 bits agree to 1e-30; if not, the K 64 numbers are not reported. Output: spreads K 64 - K 56 and K 56 - K 48 at D = 70 ... 240,
the A7-only and LOO-3 misses of K 64 at the four new rows."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
from flint import arb, ctx  # noqa: E402

import fitlib as L  # noqa: E402

rows = L.load_a7_rows()
recs = L.new_direct_records()
new_idx = []
for Ds, Dl, sig, path in recs:
    new_idx.append(len(rows))
    rows.append(L.make_row(Ds, Dl, sig, "direct", path, "new"))
G = [70.0 + 10 * k for k in range(18)]
g_idx = []
for D in G:
    g_idx.append(len(rows))
    rows.append(L.synth_row(f"{D:.1f}", 1.0, "grid"))
vals = {}
for K, bits in ((48, 256), (56, 256), (64, 512), (64, 1024)):
    B = L.Base(rows, K, bits)
    c0, N0, cert0 = B.solve()
    c1, N1, cert1 = B.solve(add=[B.item(i) for i in new_idx])
    Nr, gr = B.system(add=[B.item(i) for i in new_idx])
    ctx.prec = bits
    rad = max(float(Nr.solve(gr)[jj, 0].rad()) for jj in range(K + 1))
    print(f'K {K} bits {bits}: max radius of the ball solution (with rows) {rad:.1e}', flush=True)
    v = dict(A7=[B.value(c0, B.T[i]) for i in g_idx], new=[B.value(c1, B.T[i]) for i in g_idx], cert=(cert0, cert1))
    v["loo"] = {}
    for i in new_idx:
        cl, _, _ = B.solve(add=[B.item(k) for k in new_idx if k != i])
        v["loo"][rows[i].Ds] = float((B.value(cl, B.T[i]) - rows[i].y) / arb(rows[i].sigma))
    v["a7miss"] = {rows[i].Ds: float((B.value(c0, B.T[i]) - rows[i].y) / arb(rows[i].sigma)) for i in new_idx}
    vals[(K, bits)] = v
    print(f"K {K} bits {bits}: certified {cert0, cert1}; A7-only miss (err_sum) {', '.join(f'{d}: {m:+.2f}' for d, m in v['a7miss'].items())}; "
          f"LOO-3 miss {', '.join(f'{d}: {m:+.2f}' for d, m in v['loo'].items())}", flush=True)
ctx.prec = 600
d = max(float(abs(a - b)) for a, b in zip(vals[(64, 512)]["new"], vals[(64, 1024)]["new"]))
d2 = max(float(abs(a - b)) for a, b in zip(vals[(64, 512)]["A7"], vals[(64, 1024)]["A7"]))
print(f"K 64 grid values, 512 against 1024 bits: with rows {d:.2e}, A7 {d2:.2e}; rule: at most 1e-30 -> {'OK' if max(d, d2) <= 1e-30 else 'NOT OK'}")
print("| D | K56-K48 A7 | K64-K56 A7 | K56-K48 +4 rows | K64-K56 +4 rows |")
print("|---|---|---|---|---|")
for j, D in enumerate(G):
    f = lambda a, b, key: float(vals[a][key][j] - vals[b][key][j])  # noqa: E731
    print(f"| {D:g} | {f((56, 256), (48, 256), 'A7'):+.2e} | {f((64, 512), (56, 256), 'A7'):+.2e} | {f((56, 256), (48, 256), 'new'):+.2e} | {f((64, 512), (56, 256), 'new'):+.2e} |")
