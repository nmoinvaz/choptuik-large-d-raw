"""A-scan (#1199): at fixed state and point xi_a, the Taylor radius of the warped chart against the tilt amplitude A. If the pair is the chart's,
R follows the margin g_p (R omega / g_p constant); if it is the solution's, R does not depend on A.
usage: ascan.py STATE.npz OUT.json XI1,XI2,... [--K=300] [--As=0,0.25,0.5,1,2,4]   (A in units of the state's own A, or 1.45e-3 for an x-chart state)"""
import json
import sys

import numpy as np

sys.path.insert(0, "/home/sprite/out1199/scripts")
sys.path.insert(0, "/home/sprite/out1193/scripts")
import analysis_w as AW  # noqa: E402
import e1lib as L  # noqa: E402
import warp as W  # noqa: E402

args = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=") for a in sys.argv[1:] if a.startswith("--"))
path, out = args[0], args[1]
xis = [float(v) for v in args[2].split(",")]
K = int(opt.get("K", 300))
fac = [float(v) for v in opt.get("As", "0,0.25,0.5,1,2,4").split(",")]
S = L.load(path)
D, M, Delta = S["D"], S["M"], S["Delta"]
om = 2 * np.pi / Delta
A0 = S["meta"].get("A", 1.45e-3)
nodes = {round(n["x"], 9): n for n in S["nodes"]}
rows = []
for xi in xis:
    for f in fac:
        A = f * A0
        tilt = W.make_tilt(S, A=A)
        base = 0.01 if xi < 0.015 else 0.02
        mr = W.WMarcher(D, M, Delta, tilt)
        try:
            sol = mr.march(nodes[base], xi, xs=np.array([xi]))
            ok = sol.success
        except AssertionError:
            ok = False
        if not ok:
            rows.append(dict(xi=xi, f=f, A=A, fails=True))
            print("xi %.5f A %.3e (%.2f A0): march fails (the curve meets x = c)" % (xi, A, f), flush=True)
            continue
        nd = mr.node(xi, sol.y[:, 0])
        with np.errstate(all="ignore"):
            r, P = AW.analyze_w(S, nd, tilt, K=K)
        # margin along the march up to xi (a march that reached xi had g_p > 0 all the way)
        rows.append(dict(xi=xi, f=f, A=A, g_x=r["g_x"], g_p=r["g_p"], R=r["head"]["R"], phi=r["head"]["phi"], field=r["head"]["field"],
                         spread=r["estimator_spread"], R_om_gp=r["R_omega_over_gp"], R_om_gx=r["R_omega_over_gx"]))
        print("xi %.5f A %.3e (%.2f A0): g_x %+.3e g_p %.3e | R %.4e phi %.3f | R om/g_p %.3f  R om/g_x %s | estimators %.2e..%.2e" % (
            xi, A, f, r["g_x"], r["g_p"], r["head"]["R"], r["head"]["phi"], r["R_omega_over_gp"], ("%.3f" % r["R_omega_over_gx"]) if r["R_omega_over_gx"] else "-", *r["estimator_spread"]), flush=True)
json.dump(dict(state=path.split("/")[-1], D=D, M=M, A0=A0, K=K, rows=rows), open(out, "w"), indent=1, default=float)
