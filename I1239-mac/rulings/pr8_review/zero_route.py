"""t5: newton_od at it_max 0: auto runs the Python loop (no rust mark), rust raises"""
import sys, numpy as np
sys.path.insert(0, ".")
import newton_od_check as C
from hpkernel import driver as drv
from octo_corrector import PinnedO, newton_od
zq, meta = drv.load_q(C.STATE)
s = drv.make_solver(meta["D"], meta["M"], nodes=list(meta["nodes"]), kt=meta.get("kt", 36), kc=meta.get("kc", 146),
                    ks=meta.get("ks", 130), threads=4, kfreeze=13)
s.set_segs(s.plan(zq[0], zq[1], 1e-32, 0.05))
zs = [np.ascontiguousarray(np.asarray(p, dtype=float)) for p in C.o8_of_q(zq)]
c8 = [np.ascontiguousarray(np.asarray(p, dtype=float)) for p in s.residual_o(zs)]
z0 = [zs[0].copy(), zs[1].copy()] + [np.zeros_like(zs[0]) for _ in range(6)]
so = PinnedO(s, c8[0], c8[1], c8=[p.copy() for p in c8])
z, hist, conv = newton_od(so, [p.copy() for p in z0], tol=1e-60, it_max=0, verbose=False, engine="auto")
bad = any(r.get("engine") == "rust" for r in hist)
print(f"auto it_max 0: converged {conv}, records {len(hist)}, rust mark {bad}")
try:
    newton_od(so, [p.copy() for p in z0], tol=1e-60, it_max=0, verbose=False, engine="rust")
    print("rust it_max 0: no error"); bad = True
except ValueError as e:
    print(f"rust it_max 0: raised ({e})"); bad = bad or "it_max 0" not in str(e)
print("PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)
