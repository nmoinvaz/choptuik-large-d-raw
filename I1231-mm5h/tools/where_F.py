"""Where |F| of a pilot state lives: the residual's largest entries by index, block and the last (phase) row.
    PYTHONPATH=SITE python where_F.py HPDIR STATE.npz [--threads N]"""
import os
import sys

HPD = os.path.abspath(sys.argv[1])
sys.path[:0] = [HPD, os.path.join(HPD, "i1153")]
import numpy as np  # noqa: E402
import pilot  # noqa: E402
from hpkernel.driver import load  # noqa: E402

a = sys.argv
threads = int(a[a.index("--threads") + 1]) if "--threads" in a else 4
zh, zl, meta = load(a[2])
segs_t, iv = [list(g) for g in meta["segs"]], int(meta["iv"])
ch = pilot.Chart(zh, zl, meta, threads, float(meta["A"]), float(meta["kappa"]), 0, 1e-30, 0.05, segs_t, iv, print)
fh, fl = ch.s.residual(zh, zl)
f = np.abs(np.asarray(fh) + np.asarray(fl))
M, K = int(meta["M"]), len(meta["nodes"])
print("L", len(f), "K", K, "max", f.max(), "last row", f[-1], "phase-row-ish tail", f[-3:])
o = np.argsort(f)[::-1][:12]
for i in o:
    print(" idx", i, "|F|", f[i])
# block bounds: 0..4M centre series?, then 4M per node; report max per 4M-block
for b in range(0, len(f) - 1, 4 * M):
    print(" rows", b, "-", min(b + 4 * M, len(f)) - 1, "max", f[b:b + 4 * M].max())
