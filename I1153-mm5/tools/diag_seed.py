"""Where the residual of a resampled seed sits: |F| per node block and its angular spectrum, on pilot.Chart built from the state's meta
(plan as stored, or --replan). python diag_seed.py STATE.npz [--replan] [--threads N]"""
import os
import sys

HP = os.path.expanduser("~/Source/choptuik-i1231r5/hp")
sys.path[:0] = [HP, os.path.join(HP, "i1153")]
import numpy as np  # noqa: E402
import lowD_dd  # noqa: E402
import pilot  # noqa: E402
from hpkernel.driver import load  # noqa: E402

a = sys.argv
th = int(a[a.index("--threads") + 1]) if "--threads" in a else 3
zh, zl, meta, segs_t, iv = pilot.start_state(*load(a[1]))
M = int(meta["M"])
ch = pilot.Chart(zh, zl, meta, th, 0.00145, 5.5, 0, 1e-30, 0.05, segs_t, iv, print)
if "--replan" in a:
    ch.replan(zh, zl, 1e-30, 0.05)
if "--replan_all" in a:   # every segment replanned at the state, not only the valley's (pilot --replan does the valley only)
    ch.set(0)
    ch.segs = [list(g) for g in ch.s.plan(zh, zl, 1e-30, 0.05)]
    ch.s.set_segs(ch.segs)
    print("steps per segment, stored plan -> replanned:", [(len(x) - 1, len(y) - 1) for x, y in zip(segs_t, ch.segs)])
fh, fl = ch.s.residual(zh, zl)
F = np.abs(np.asarray(fh) + np.asarray(fl))
nb = (len(F) - 1) // (4 * M)
print(f"{os.path.basename(a[1])} M {M} steps in the valley {len(ch.segs[ch.b]) - 1} max|F| {F.max():.3e} Delta row {F[-1]:.2e}")
for b in range(nb):
    blk = F[b * 4 * M:(b + 1) * 4 * M].reshape(4, M)
    print(f"block {b:2d}: " + " ".join(f"{x:.1e}" for x in blk.max(axis=1)) + ("  <- valley" if b in (ch.b, ch.b + 1) else ""))
big = int(np.argmax(F[:-1])); b, r = divmod(big, 4 * M)
print(f"largest at block {b}, component {r // M}, theta index {r % M} of {M}")
v = (np.asarray(fh) + np.asarray(fl))[b * 4 * M + (r // M) * M:b * 4 * M + (r // M + 1) * M]
s = np.abs(np.fft.rfft(v))
q = [int(x) for x in np.argsort(s)[::-1][:6]]
print("that component's top Fourier modes (of the half grid, mode q of 2M points):", q, [f"{s[i]:.1e}" for i in q])
