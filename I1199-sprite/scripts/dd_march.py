"""Double-double march in the warped chart from the stored dd nodes to chosen xi (#1199): left targets (xi < 0.015) from node 0.01 forward,
right targets from node 0.02 backward. The steps are hp's stored plan of the tilted state (order kt, tolerance 1e-30) with the targets inserted,
or, for an x-chart state, an adaptive plan (order 36, last scaled term <= 1e-31). Check: the march's end at the other node of the
plan (--full=1) and the chain control chain_dd.py.
usage: dd_march.py STATE.npz OUT.npz TARGETS(comma) [--A=1.45e-3] [--plan=stored|adaptive] [--K=36] [--tol=1e-31] [--side=left|right|both] [--tilt=none (x chart, adaptive plan)]"""
import sys
import time

import numpy as np

sys.path.insert(0, "/home/sprite/out1199/scripts")
sys.path.insert(0, "/home/sprite/out1193/scripts")
import e1lib as L  # noqa: E402
import mpw as Q  # noqa: E402
import warp as W  # noqa: E402

args = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=") for a in sys.argv[1:] if a.startswith("--"))
path, out = args[0], args[1]
targets = [float(v) for v in args[2].split(",")]
K = int(opt.get("K", 36))
tol = float(opt.get("tol", "1e-31"))
A = Q.Arith(2)
S = L.load(path)
Sd = Q.load_dd(path)
M, D, Delta = Sd["M"], Sd["D"], Sd["Delta"]
tilt = None if opt.get("tilt") == "none" else (W.make_tilt(S, A=float(opt["A"])) if "A" in opt else W.make_tilt(S))
plan_kind = opt.get("plan", "stored" if ("iv" in S["meta"] and tilt is not None) else "adaptive")
b = [i for i in range(len(Sd["nodes"]) - 1) if abs(Sd["nodes"][i]["x"] - W.XA) < 1e-12][0]
stored = Sd["meta"]["segs"][b] if plan_kind == "stored" else None
Q.dmat_mp(A, M)


def run(side, tgts):
    start = Sd["nodes"][b if side == "left" else b + 1]
    st = dict(x=start["x"], p=start["p"], m=start["m"], a=start["a"], c=start["c"])
    if side == "left":
        tg = sorted([t for t in tgts if t < 0.015])
        pts = [x for x in stored] if stored else None
    else:
        tg = sorted([t for t in tgts if t >= 0.015], reverse=True)
        pts = [x for x in reversed(stored)] if stored else None
    saved = {}
    sgn = 1.0 if side == "left" else -1.0
    t0 = time.time()
    steps = 0
    h_try = 2e-6 * sgn
    ti = 0
    pi = 1
    while ti < len(tg):
        x0 = st["x"]
        if stored:
            nxt = pts[pi]
            land = (sgn * (tg[ti] - nxt) <= 0)  # the target lies before or at the next plan point
            x1 = tg[ti] if land else nxt
        else:
            x1 = x0 + h_try
            land = sgn * (tg[ti] - x1) <= 0
            if land:
                x1 = tg[ti]
        if x1 == x0:
            pi += 1
            continue
        new, P = Q.step_mp(A, D, Delta, st, x1, K, tilt)
        if not stored:
            tail = max(float(np.max(np.abs(P[q][0, K]))) for q in range(4))
            tail1 = max(float(np.max(np.abs(P[q][0, K - 1]))) for q in range(4))
            e = max(tail, tail1 ** (K / (K - 1)) if tail1 > 0 else 0.0)
            if e > 3 * tol:  # reject: shrink the step
                h_try = (x1 - x0) * (tol / e) ** (1.0 / K) * 0.9
                continue
            h_try = (x1 - x0) * min(1.6, (tol / max(e, 1e-300)) ** (1.0 / K) * 0.9)
            h_try = sgn * min(abs(h_try), 0.003)
        st = new
        steps += 1
        if stored and not land:
            pi += 1
        if land:
            saved[tg[ti]] = st
            ti += 1
            if stored and x1 == nxt:
                pi += 1
        if steps % 100 == 0:
            print("%s: step %d at xi %.7f (%.0fs)" % (side, steps, st["x"], time.time() - t0), flush=True)
    print("%s: %d steps, %d targets, %.0fs" % (side, steps, len(tg), time.time() - t0), flush=True)
    return saved


sides = opt.get("side", "both")
res = {}
if sides in ("left", "both") and any(t < 0.015 for t in targets):
    res.update(run("left", targets))
if sides in ("right", "both") and any(t >= 0.015 for t in targets):
    res.update(run("right", targets))
keys = sorted(res)
np.savez(out, targets=np.array(keys), **{"%s_%d" % (q, i): res[k][q] for i, k in enumerate(keys) for q in "pmac"})
print("saved", out, len(keys), "targets")
