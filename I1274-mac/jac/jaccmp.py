"""f64 Jacobian against the exact one on a converged tilted state (tilt_newton.py output), column blocks per segment"""
import sys, os, numpy as np
HP = "/Users/nathan/Source/choptuik-tilt-inward/hp"
sys.path[:0] = [HP, HP + "/i1274"]
import mode_matched as MMD, tilt_det as TD
from hpkernel.driver import load
zh, zl, meta = load(sys.argv[1])
notilt = len(sys.argv) > 2 and sys.argv[2] == "notilt"
M, nodes, grid = int(meta["M"]), list(meta["nodes"]), meta.get("map")
s = MMD.make(meta, 4)
st = meta["tilt"]
if not notilt:
    th, gp = TD.angles(M, grid)
    s.set_tilt(TD.VALLEY[0], TD.VALLEY[1], st["h_hi"], st["h_lo"], st["hp_hi"], st["hp_lo"], 0, None if grid is None else [float(g) for g in gp])
MMD.planned(s, zh, zl, 0.05)
print("tilt", not notilt, "|F|", MMD.residual_max(s, zh, zl), flush=True)
jh, jl = s.jacobian(zh, zl)  # (L, L): row = residual, column = unknown
L = len(zh)
J = np.asarray(jh)
print("L", L, "nodes", nodes, flush=True)
for tan, base in [(1, False), (4, False), (4, True)]:
    try:
        F = np.asarray(s.jacobian_f64(zh, zl, tangents=tan, dd_base=base))
    except Exception as e:
        print("f64", tan, base, "error", e); continue
    d = np.abs(F - J)
    scale = np.abs(J).max(axis=0) + 1e-300
    rel = d.max(axis=0) / scale
    worst = np.argsort(rel)[-5:][::-1]
    rows = np.argmax(d[:, worst], axis=0)
    print(f"f64 tangents {tan} dd_base {base}: max rel col diff {rel.max():.3e}; worst cols",
          [(int(j), f"{rel[j]:.2e}", "row", int(r)) for j, r in zip(worst, rows)], flush=True)
    nb = 64
    edges = np.linspace(0, L, nb + 1).astype(int)
    prof = [f"{edges[b]}:{rel[edges[b]:edges[b + 1]].max():.0e}" for b in range(nb)]
    print("  column bins (start:max rel)", " ".join(prof), flush=True)
    rr = d.max(axis=1) / (np.abs(J).max(axis=1) + 1e-300)
    print("  row bins (start:max rel)", " ".join(f"{edges[b]}:{rr[edges[b]:edges[b + 1]].max():.0e}" for b in range(nb)), flush=True)
