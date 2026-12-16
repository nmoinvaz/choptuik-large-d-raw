"""Which segment of a fresh plan carries a state's residual: the state's stored plan G1 (meta segs) against a fresh plan G2
at tol 1e-32 (rii.py --plan own's), then G1 with one segment taken from G2 at a time. Outward layout, as the walk.
Usage (from hp of a worktree, with a kernel's venv): python plan_diag.py STATE.npz [THREADS]"""
import sys
import time
from types import SimpleNamespace

import numpy as np

sys.path[:0] = [".", "i1274"]
import mode_matched as MMD  # noqa: E402
import rii  # noqa: E402

state, thr = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 1
a = SimpleNamespace(state=state, tilt=True, match="out", threads=thr, plan="stored", hmax=0.05, sigma=7.0, tol=1e-15,
                    mutate="", A=1.45e-3, kappa=5.5, seed=1, storage="block")
s, zh, zl, meta, info, used, m = rii.build(a, lambda *x: None)
g1 = [list(map(float, g)) for g in meta["segs"]]
g2 = [list(map(float, g)) for g in s.plan(zh, zl, 1e-32, 0.05)]


def res(segs):
    s.set_segs(segs)
    return MMD.residual_max(s, zh, zl)


t = time.time()
print(f"stored plan |F| {res(g1):.3e}; fresh plan |F| {res(g2):.3e} ({time.time() - t:.0f} s for both)", flush=True)
for b, (p, q) in enumerate(zip(g1, g2)):
    if p == q:
        print(f"segment {b + 1}: plans equal ({len(p) - 1} steps)", flush=True)
        continue
    mix = [list(g) for g in g1]
    mix[b] = q
    hp, hq = np.diff(p), np.diff(q)
    rel = f"max |h2/h1 - 1| {np.abs(hq / hp - 1).max():.2e} at step {int(np.abs(hq / hp - 1).argmax())}" if len(p) == len(q) \
        else f"h1 {hp.min():.3e}..{hp.max():.3e}, h2 {hq.min():.3e}..{hq.max():.3e}"
    print(f"segment {b + 1}: steps {len(p) - 1} -> {len(q) - 1}, {rel}; |F| with only this segment fresh {res(mix):.3e}",
          flush=True)
