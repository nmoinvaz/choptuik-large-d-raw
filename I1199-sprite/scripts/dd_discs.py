"""Taylor discs about double-double marched points (#1199): the n-part recursion (dd: n = 2, or qd: n = 4) on the dd states of dd_march.py, the
estimators of #1196 on its (leading-part) coefficients. lambda is the float64 run's (discsw_*.json row of the same point).
usage: dd_discs.py STATE.npz KEY MARCH_left.npz[,MARCH_right.npz] OUT.json [--tilt=none] [--n=2] [--K=300] [--only=tag1,tag2] [--A=..]
KEY: discsw_KEY.json (float64 run: points, lambda). Nodes (0.01, 0.02) are the stored dd nodes."""
import json
import sys
import time

import numpy as np

sys.path.insert(0, "/home/sprite/out1199/scripts")
sys.path.insert(0, "/home/sprite/out1193/scripts")
import analysis_w as AW  # noqa: E402
import e1lib as L  # noqa: E402
import mpw as Q  # noqa: E402
import warp as W  # noqa: E402

args = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=") for a in sys.argv[1:] if a.startswith("--"))
path, key, marches, out = args[0], args[1], args[2].split(","), args[3]
nparts = int(opt.get("n", 2))
K = int(opt.get("K", 300))
S = L.load(path)
Sd = Q.load_dd(path)
A = Q.Arith(nparts)
M, D = Sd["M"], Sd["D"]
om = 2 * np.pi / S["Delta"]
xchart = opt.get("tilt") == "none"
tilt = None if xchart else (W.make_tilt(S, A=float(opt["A"])) if "A" in opt else W.make_tilt(S))
f64 = json.load(open("/home/sprite/out1199/results/discsw_%s%s.json" % (key, "_A0" if xchart else "")))
only = opt.get("only", "").split(",") if "only" in opt else None
pts = {}
for mf in marches:
    z = np.load(mf)
    for i, t in enumerate(z["targets"]):
        pts[round(float(t), 9)] = {q: z["%s_%d" % (q, i)] for q in "pmac"}
nodes = {round(n["x"], 9): n for n in Sd["nodes"]}
Q.dmat_mp(A, M)
rows = []
for r in f64["rows"]:
    if r.get("unreachable"):
        continue
    tag, xi, lam = r["tag"], r["xi"], r["lam"]
    if only and tag not in only:
        continue
    k = round(xi, 9)
    if k in nodes:
        n_ = nodes[k]
        dd = {q: n_[q] for q in "pmac"}
        how = "stored dd node"
    elif k in pts:
        dd = pts[k]
        how = "dd march"
    else:
        continue
    nd = dict(x=xi, **dd)
    t0 = time.time()
    P = Q.coeffs_mp(A, D, Sd["Delta"], nd, K, A.f(lam), tilt)
    Pf = [A.tof(P[q].transpose(1, 0, 2).reshape(K + 1, nparts, M).transpose(1, 0, 2)).reshape(K + 1, M) if False else (P[q].sum(axis=0) if nparts == 2 else P[q][0] + P[q][1]) for q in range(4)]
    ndf = dict(x=xi, **{q: dd[q][0] + dd[q][1] for q in "pmac"})
    gx, gp = W.gaps(ndf, tilt, om)
    res = AW.estimate(Pf, ndf, D, M, om, gx, gp, lam, K, None if tilt is None else tilt["A"])
    res.update(tag=tag, how=how, arithmetic="dd" if nparts == 2 else "qd", seconds=time.time() - t0, R_f64=r["head"]["R"])
    rows.append(res)
    h = res["head"]
    print("%-18s xi %.6f g_x %+.3e g_p %.3e | R %s %.4e (%s, %s) phi %.3f | f64 %.4e ratio %.2f | R om/g_p %.3f | est %.2e..%.2e | %.0fs" % (
        tag, xi, gx, gp, res["arithmetic"], h["R"], h["field"], h["kind"], h["phi"], r["head"]["R"], h["R"] / r["head"]["R"], res["R_omega_over_gp"] or float("nan"),
        *res["estimator_spread"], res["seconds"]), flush=True)
    json.dump(dict(state=path.split("/")[-1], key=key, D=D, M=M, n=nparts, K=K, xchart=xchart, rows=rows), open(out, "w"), indent=1, default=float)
