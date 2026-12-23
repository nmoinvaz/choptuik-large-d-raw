"""Which block, field and time harmonic holds |F| of a held form-S state: diag_block.py HP STATE.npz SEED.npz (SEED gives the held values)."""
import sys

import numpy as np

sys.path.insert(0, sys.argv[1])
import mpmath as mp  # noqa: E402
from form_s import HeldS, blocks_s, held_field, make_solver_s  # noqa: E402
from octo_corrector import load_o  # noqa: E402

mp.mp.dps = 60
z, m = load_o(sys.argv[2])
seed, _ = load_o(sys.argv[3])
M, nodes = int(m["M"]), list(m["nodes"])
sh = make_solver_s(mp.mpf(m["D_str"]), M, nodes, kt=int(m.get("kt", 36)), kc=int(m["kc"]), ks=int(m["ks"]), threads=4, kfreeze=3, segs=m["segs"],
                   mob=float(m["hmob"]))
F = HeldS(sh, M, len(nodes), held_field(seed, M)).residual_s([np.ascontiguousarray(np.asarray(p)) for p in z])
v = np.asarray(F[0]) + np.asarray(F[1])
K = (len(v) - 1) // (3 * M) - 1
print("nodes", nodes, "max |F| per block", " ".join("%.2e" % x for x in blocks_s(F, M, K)))
for b in range(K + 1):
    for f in range(3):
        x = v[b * 3 * M + f * M:b * 3 * M + (f + 1) * M]
        c = np.array([abs(np.sum(x * np.exp(-1j * np.pi * k * np.arange(M) / M))) * 2 / M for k in range(M)])
        top = np.argsort(c)[::-1][:3]
        print(f"block {b} field {f}: max {np.abs(x).max():.2e}  harmonics " + " ".join(f"k{k}={c[k]:.1e}" for k in top))
