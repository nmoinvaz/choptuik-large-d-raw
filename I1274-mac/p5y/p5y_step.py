"""One mixed Newton step (f64 Jacobian in block storage, residual in double-double) on p5y_D3.0300_M320 with an
accurate plan of its own (tol 1e-32, hmax 0.05, outward layout) and the pilot's chart: the step's Delta component
sizes the plan error of the stored Delta. Then |F| after the step."""
import sys, os, time, numpy as np
HP = "/Users/nathan/Source/choptuik-tilt-inward/hp"
sys.path[:0] = [HP, HP + "/i1274", HP + "/i1153"]
import mode_matched as MMD, tilt_det as TD
from hpkernel.driver import load
from pilot import tilt_chart
t0 = time.time()
zh, zl, meta = load(sys.argv[1])
zh, zl = np.asarray(zh, float), np.asarray(zl, float)
M = int(meta["M"])
s = MMD.make(meta, int(sys.argv[2]), match_node=None)
iv, A, kappa = int(meta["iv"]), float(meta["A"]), float(meta["kappa"])
h, hp, _ = tilt_chart(None, M, TD.VALLEY[0], A, kappa, iv)
s.set_tilt(TD.VALLEY[0], TD.VALLEY[1], list(h), [0.0] * M, list(hp), [0.0] * M, 0, None)
segs = MMD.planned(s, zh, zl, 0.05)
print(f"[{time.time()-t0:6.0f} s] plan {sum(len(x) for x in segs) if isinstance(segs[0], (list, tuple)) else len(segs)} entries; |F| {MMD.residual_max(s, zh, zl):.3e}; Delta {zh[-1]!r} + {zl[-1]!r}", flush=True)
dh, dl, Fh, Fl, pmin, pmax = s.newton_mixed(zh, zl)
print(f"[{time.time()-t0:6.0f} s] step: dDelta {dh[-1] + dl[-1]:.6e}, max|dz| {np.abs(np.asarray(dh)).max():.3e}, pivots {pmin:.2e}..{pmax:.2e}", flush=True)
nh, nl = np.asarray(zh) + np.asarray(dh), np.asarray(zl) + np.asarray(dl)
print(f"[{time.time()-t0:6.0f} s] |F| after the step {MMD.residual_max(s, nh, nl):.3e}", flush=True)
