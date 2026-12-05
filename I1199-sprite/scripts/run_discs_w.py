"""Discs in the warped chart at the physical points of #1196 (same numbers xi_a = x_a), one state (#1199 step 2).
usage: run_discs_w.py STATE.npz KEY1196 OUT.json [--A=..] [--K=300] [--extra=1] [--mutate=m]
KEY1196: the key of ~/out1196/results/discs_KEY.json whose rows give the points (nodes, valley, ladders)."""
import json
import sys
import time

import numpy as np

sys.path.insert(0, "/home/sprite/out1199/scripts")
sys.path.insert(0, "/home/sprite/out1193/scripts")
import analysis_w as AW  # noqa: E402
import e1lib as L  # noqa: E402
import warp as W  # noqa: E402

args = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=") for a in sys.argv[1:] if a.startswith("--"))
path, key, out = args[0], args[1], args[2]
K = int(opt.get("K", 300))
mut = opt.get("mutate", "")
S = L.load(path)
D, M, Delta = S["D"], S["M"], S["Delta"]
om = 2 * np.pi / Delta
A = float(opt["A"]) if "A" in opt else None
tilt = W.make_tilt(S, A=A)
nodes = {round(n["x"], 9): n for n in S["nodes"]}
mr = W.WMarcher(D, M, Delta, tilt, "")
j1196 = json.load(open("/home/sprite/out1196/results/discs_%s.json" % key))
pts = [(r["tag"], r["x"]) for r in j1196["rows"] if r["tag"] != "node 0.005"]  # 0.005 lies outside the tilted segment: the chart is the x chart
if opt.get("extra", "1") == "1":
    pts += [("xi %.4f" % v, v) for v in (0.0125, 0.013, 0.0135, 0.014, 0.0145, 0.015, 0.0155, 0.016)]
rows = []


def get_node(xi):
    k = round(xi, 9)
    if k in nodes:
        return nodes[k], "stored node"
    base = 0.01 if xi < 0.015 else 0.02
    try:
        sol = mr.march(nodes[base], xi, xs=np.array([xi]))
    except AssertionError as e:  # the x chart: the march meets x = c
        return None, "march fails: " + str(e)
    if not sol.success:
        return None, "march fails: " + sol.message
    return mr.node(xi, sol.y[:, 0]), "marched from %g in xi (DOP853, rtol 1e-12)" % base


for tag, xi in pts:
    t0 = time.time()
    nd, how = get_node(xi)
    if nd is None:
        rows.append(dict(tag=tag, xi=xi, how=how, unreachable=True))
        print("%-18s xi %.6f  %s" % (tag, xi, how), flush=True)
        continue
    with np.errstate(all="ignore"):
        r, P = AW.analyze_w(S, nd, tilt, K=K, mutate=mut)
    r.update(tag=tag, how=how, seconds=time.time() - t0)
    rows.append(r)
    h = r["head"]
    print("%-18s xi %.6f g_x %+.3e g_p %.3e | R %.4e (%s, %s) phi %.3f | R om/g_x %s R om/g_p %.3f | DS sup %.3e hankel %.3e LS3 %.3e | %.1fs" % (
        tag, xi, r["g_x"], r["g_p"], h["R"], h["field"], h["kind"], h["phi"], ("%.3f" % r["R_omega_over_gx"]) if r["R_omega_over_gx"] else "-",
        r["R_omega_over_gp"] or float("nan"), r["fields"]["all"]["ds_half"], r["hankel_ds"][1], r["fields"]["all"]["ls3"], r["seconds"]), flush=True)
    json.dump(dict(state=path.split("/")[-1], key=key, D=D, M=M, A=tilt["A"], kappa=tilt["kappa"], iv=tilt["iv"], K=K, mutate=mut or "none", rows=rows), open(out, "w"), indent=1, default=float)
