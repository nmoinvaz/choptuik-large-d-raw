"""Planted control (#1199 step 1): chain my warped-chart Taylor steps (order kt) along hp's stored tilted plan of the valley
segment [0.01, 0.02] from node 0.01 and compare with the stored node 0.02 (field by field, relative to that field's largest value).
Bar (written before the run): 1e-9, the bar of #1196's x-chart chain; the stored states close their own plan to 3e-31 in
double-double, so a float64 chain should land within about 1e-12. Mutations must exceed the bar.
usage: chain_check.py STATE.npz OUT.json [--mutate=m] [--bar=1e-9] [--plan=segs|own]"""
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
mut = opt.get("mutate", "")
bar = float(opt.get("bar", "1e-9"))
S = L.load(path)
D, M, Delta = S["D"], S["M"], S["Delta"]
meta = S["meta"]
kt = int(meta.get("kt", 36))
segs = meta["segs"]
b = [i for i in range(len(S["nodes"]) - 1) if abs(S["nodes"][i]["x"] - W.XA) < 1e-12][0]
xs = segs[b]
tilt = W.make_tilt(S)
n0, n1 = S["nodes"][b], S["nodes"][b + 1]
om = 2 * np.pi / Delta
st = dict(x=n0["x"], p=n0["p"], m=n0["m"], a=n0["a"], c=n0["c"])
t0 = time.time()
margin, gapm = np.inf, np.inf
at_m, at_g = None, None
tols = []
for i in range(len(xs) - 1):
    st["x"] = xs[i]
    with np.errstate(all="ignore"):
        st, P = W.step_w(D, Delta, st, xs[i + 1], kt, tilt, mut)
    N = [np.max(np.abs(Y), axis=1) for Y in P]
    tols.append(max(max(n[kt - 1] for n in N), max(n[kt] for n in N)))
    if not np.all(np.isfinite(st["p"])):
        break
    xx, _, xt = W.xfield(tilt, xs[i + 1])
    d = st["c"] - xx
    mg = d + om * xt
    if mg.min() < margin:
        margin, at_m = float(mg.min()), (xs[i + 1], int(mg.argmin()))
    if d.min() < gapm:
        gapm, at_g = float(d.min()), (xs[i + 1], int(d.argmin()))
err = {q: float(np.max(np.abs(st[q] - n1[q])) / np.max(np.abs(n1[q]))) if np.all(np.isfinite(st[q])) else float("inf") for q in "pmac"}
worst = max(err.values())
try:
    js = json.load(open(path.replace(".npz", ".json")))
    ref = dict(margin_min=js["final"]["margin_min"], margin_xi=js["final"]["margin_xi"], margin_idx=js["final"]["margin_theta_index"],
               gap_min=js["final"]["gap_min"], gap_xi=js["final"]["gap_xi"], gap_idx=js["final"]["gap_theta_index"], steps=js.get("steps_tilted"))
except Exception:
    ref = None
res = dict(state=path.split("/")[-1], D=D, M=M, mutate=mut or "none", kt=kt, steps=len(xs) - 1, A=tilt["A"], kappa=tilt["kappa"], iv=tilt["iv"],
           err=err, worst=worst, bar=bar, margin_min=margin, margin_at=at_m, gap_min=gapm, gap_at=at_g, hp_json=ref,
           tol_med=float(np.median(tols)), seconds=time.time() - t0)
json.dump(res, open(out, "w"), indent=1, default=float)
print("%s M %d D %.4f plan %d steps  mutate=%s  worst rel err %.2e (p %.1e m %.1e a %.1e c %.1e)  [%.0fs]" % (
    res["state"], M, D, len(xs) - 1, mut or "none", worst, err["p"], err["m"], err["a"], err["c"], time.time() - t0))
print("  my margin min(c-x+om x_th) %.6e at xi %.6f idx %s | gap min %.6e at xi %.6f idx %s | median implied tol %.1e" % (
    margin, at_m[0] if at_m else np.nan, at_m[1] if at_m else None, gapm, at_g[0] if at_g else np.nan, at_g[1] if at_g else None, np.median(tols)))
if ref:
    print("  hp json  margin %.6e at xi %.6f idx %d | gap %.6e at xi %.6f idx %d" % (ref["margin_min"], ref["margin_xi"], ref["margin_idx"], ref["gap_min"], ref["gap_xi"], ref["gap_idx"]))
ok = worst <= bar
print("RESULT mutate=%s: %s (bar %.0e)" % (mut or "none", "within bar" if ok else "EXCEEDS bar", bar))
sys.exit(0 if ok else 1)  # a mutated run is expected to exit 1
