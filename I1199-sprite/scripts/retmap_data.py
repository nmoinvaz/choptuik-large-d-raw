"""c(xi, theta) on a grid for the return map (#1202 step 2): every stored interval [x_b, x_{b+1}] is marched from its lower node with hp's
equations in float64 (DOP853, rtol 1e-12): in the x chart (xi = x), and on [0.01, 0.02] in the warped chart of #1153 when the state is tilted.
Each interval's end is compared with the stored next node (the march's own check, same as #1193 section 6.4 and #1199's march_check).
usage: retmap_data.py STATE.npz OUT.npz [--tilt=auto|none]   (auto: the state's own tilt if its meta has one, else the x chart)"""
import json
import sys
import time

import numpy as np

sys.path.insert(0, "/home/sprite/out1199/scripts")
sys.path.insert(0, "/home/sprite/out1193/scripts")
import e1lib as L  # noqa: E402
import warp as W  # noqa: E402

args = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=") for a in sys.argv[1:] if a.startswith("--"))
path, out = args[0], args[1]
S = L.load(path)
D, M, Delta = S["D"], S["M"], S["Delta"]
tilted = "iv" in S["meta"] and opt.get("tilt", "auto") != "none"
tilt = W.make_tilt(S) if tilted else None
mr = W.WMarcher(D, M, Delta, tilt)
nodes = S["nodes"]
xs_all, C_all, ends = [], [], []
t0 = time.time()
for b in range(len(nodes) - 1):
    x0, x1 = nodes[b]["x"], nodes[b + 1]["x"]
    if abs(x0 - W.XA) < 1e-12 and abs(x1 - W.XB) < 1e-12:
        grid = np.linspace(x0, x1, 201)
    else:
        grid = np.geomspace(x0, x1, 25)
    sol = mr.march(nodes[b], x1, xs=grid)
    assert sol.success, (b, sol.message)
    C = sol.y[3 * M:].T  # (len(grid), M)
    e = max(float(np.max(np.abs(sol.y[i * M:(i + 1) * M, -1] - nodes[b + 1]["pmac"[i]])) / np.max(np.abs(nodes[b + 1]["pmac"[i]]))) for i in range(4))
    ends.append(dict(seg=b, x0=x0, x1=x1, end_rel=e, nfev=int(sol.nfev)))
    lo = 0 if b == 0 else 1  # drop the duplicate left end
    xs_all.append(grid[lo:])
    C_all.append(C[lo:])
    print("interval %2d %.6g -> %.6g: end vs stored node %.2e  (%.0fs)" % (b, x0, x1, e, time.time() - t0), flush=True)
xi = np.concatenate(xs_all)
Cg = np.vstack(C_all)
# centre data for the extension below the first node: c(0, theta) = c0 (stored)
meta = dict(D=D, M=M, Delta=Delta, tilted=bool(tilted), A=None if tilt is None else tilt["A"], kappa=None if tilt is None else tilt["kappa"],
            iv=None if tilt is None else tilt["iv"], state=path.split("/")[-1], ends=ends, c0=list(map(float, S["c0"])))
np.savez(out, xi=xi, C=Cg, h=(np.zeros(M) if tilt is None else tilt["h"]), hp=(np.zeros(M) if tilt is None else tilt["hp"]), meta=json.dumps(meta))
print("saved %s: %d xi points, worst interval end %.2e" % (out, len(xi), max(e["end_rel"] for e in ends)))
