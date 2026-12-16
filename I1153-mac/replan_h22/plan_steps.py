"""Steps per segment of a walk state's stored plan and of fresh plans at given tolerances (rii.build's solver, outward)."""
import sys
import time
from types import SimpleNamespace

sys.path.insert(0, "i1274")
import rii  # noqa: E402

state = sys.argv[1]
a = SimpleNamespace(state=state, tilt=True, match="out", threads=1, plan="stored", hmax=0.05, sigma=7.0, tol=1e-15,
                    mutate="", A=1.45e-3, kappa=5.5, seed=1, storage="block")
s, zh, zl, meta, info, used, m = rii.build(a, lambda *x: None)
stored = [len(g) - 1 for g in meta["segs"]]
print("stored", sum(stored), stored)
for tol in (1e-30, 1e-32):
    t = time.time()
    segs = s.plan(zh, zl, tol, 0.05)
    n = [len(g) - 1 for g in segs]
    print(f"tol {tol:g}", sum(n), n, f"{time.time() - t:.0f} s")
