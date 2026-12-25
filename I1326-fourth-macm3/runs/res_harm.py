"""res_harm.py STATE.npz [--kc=N] [--kf=K]: form S's residual, block by block, as harmonics per field (p, m, c)."""
import sys
import numpy as np
import form_s as fs
from harm import harm, is_odd
from octo_corrector import load_o
from mpmath import mp

a = dict(x.split("=") for x in sys.argv[2:])
z8, meta = load_o(sys.argv[1])
M, nodes = int(meta["M"]), list(meta["nodes"])
with mp.workdps(60):
    D = mp.mpf(meta["D_str"])
kc = int(a.get("--kc", meta["kc"]))
s = fs.make_solver_s(D, M, nodes, segs=meta["segs"], mob=float(meta.get("hmob", 0) or 0), kt=int(meta.get("kt", 36)), kc=kc,
                     ks=int(meta["ks"]), threads=5, kfreeze=int(a.get("--kf", meta.get("kfreeze", 13))))
F = s.residual_s(z8)
v = np.asarray(F[0]) + np.asarray(F[1])
for b in range(len(nodes) + 1):
    blk = v[3 * M * b:3 * M * (b + 1)]
    if b not in (0, 1):
        continue
    for f, name in enumerate("pmc"):
        h = harm(blk[f * M:(f + 1) * M], is_odd(name))
        print(f"kc {kc} block {b} {name}: " + " ".join(f"{k}:{x:.0e}" for k, x in h.items() if x > 1e-14))
