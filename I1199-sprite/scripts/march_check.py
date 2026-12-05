"""Planted control for an x-chart state (#1199 step 1): hp's recipe tilt (A, kappa 5.5, valley index at the node 0.01) marched with
DOP853 in xi from node 0.01 to node 0.02 must land on the stored node 0.02 to the tau truncation of the two charts: bars written
before the run, those of #1153's K2 (1e-6 at M 320, 1.5e-7 at M 384; each field relative to its own largest value). The control
--mutate=nochart (omega x_theta dropped) must exceed the bar.
usage: march_check.py STATE.npz OUT.json [--A=1.45e-3] [--mutate=m] [--bar=1e-6]"""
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
A = float(opt.get("A", "1.45e-3"))
mut = opt.get("mutate", "")
S = L.load(path)
D, M, Delta = S["D"], S["M"], S["Delta"]
bar = float(opt.get("bar", "1e-6" if M <= 320 else "1.5e-7"))
n0 = [n for n in S["nodes"] if abs(n["x"] - W.XA) < 1e-12][0]
n1 = [n for n in S["nodes"] if abs(n["x"] - W.XB) < 1e-12][0]
tilt = W.make_tilt(S, A=A, kappa=5.5, iv=None) if "iv" not in S["meta"] else W.make_tilt(S, A=A)
mr = W.WMarcher(D, M, Delta, tilt, mut)
om = 2 * np.pi / Delta
xs = np.linspace(W.XA, W.XB, 2001)
t0 = time.time()
sol = mr.march(n0, W.XB, xs=xs)
assert sol.success, sol.message
ok_end = sol.y[:, -1]
err = {}
for i, q in enumerate("pmac"):
    e = ok_end[i * M:(i + 1) * M]
    err[q] = float(np.max(np.abs(e - n1[q])) / np.max(np.abs(n1[q])))
worst = max(err.values())
mg, gp = [], []
for j, xi in enumerate(xs):
    c = sol.y[3 * M:, j]
    x, _, xt = W.xfield(tilt, xi)
    mg.append(float((c - x + om * xt).min()))
    gp.append(float((c - x).min()))
mg, gp = np.array(mg), np.array(gp)
res = dict(state=path.split("/")[-1], D=D, M=M, A=A, kappa=tilt["kappa"], iv=tilt["iv"], mutate=mut or "none", err=err, worst=worst, bar=bar,
           margin_min=float(mg.min()), margin_xi=float(xs[mg.argmin()]), gap_min=float(gp.min()), gap_xi=float(xs[gp.argmin()]),
           nfev=int(sol.nfev), seconds=time.time() - t0)
json.dump(res, open(out, "w"), indent=1)
print("%s M %d D %.4f A %.3g mutate=%s: end node vs stored 0.02: worst %.2e (p %.1e m %.1e a %.1e c %.1e), bar %.1e | margin min %.4e at xi %.5f | min(c-x) %.4e at xi %.5f [%.0fs]" % (
    res["state"], M, D, A, mut or "none", worst, err["p"], err["m"], err["a"], err["c"], bar, res["margin_min"], res["margin_xi"], res["gap_min"], res["gap_xi"], res["seconds"]))
sys.exit(0 if worst <= bar else 1)
