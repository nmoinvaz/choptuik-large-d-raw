"""Does the float64 rounding of hp's chart (h, h') limit the warped-chart radius? (#1199)
At the stored node 0.01 the state is the same in the x chart and in the warped chart (beta = beta' = 0 there). Taylor discs of K 300 orders about
the same dd node, in dd arithmetic, with three charts: the x chart (no tilt), the warped chart with hp's float64 h, h', and the warped chart
with h, h' evaluated in dd from their closed forms (mpw.exact_tilt). Pass rule written before the run: if the chart's rounding noise is what limits
the warped radius, R(exact chart) is within 10% of R(x chart) and above R(float64 chart) by more than 10%; if not, the three agree within 10%.
usage: chart_noise_test.py STATE.npz KEY"""
import json, sys
import numpy as np
sys.path.insert(0, "/home/sprite/out1199/scripts"); sys.path.insert(0, "/home/sprite/out1193/scripts")
import analysis_w as AW, e1lib as L, mpw as Q, warp as W

path, key = sys.argv[1], sys.argv[2]
S = L.load(path); Sd = Q.load_dd(path); A = Q.Arith(2)
M, D = Sd["M"], Sd["D"]; om = 2 * np.pi / S["Delta"]
f64 = json.load(open("/home/sprite/out1199/results/discsw_%s.json" % key))
t64 = W.make_tilt(S)
texact = Q.exact_tilt(A, t64, M)
out = {}
for tag in ("node 0.01", "node 0.02"):
    r0 = [r for r in f64["rows"] if r["tag"] == tag][0]
    nd_dd = [n for n in Sd["nodes"] if abs(n["x"] - r0["xi"]) < 1e-12][0]
    lam = r0["lam"]
    for nm, tilt in (("x chart", None), ("warped, hp's float64 h, h'", t64), ("warped, exact h, h' (dd)", texact)):
        K = 300
        P = Q.coeffs_mp(A, D, Sd["Delta"], dict(x=r0["xi"], **{q: nd_dd[q] for q in "pmac"}), K, A.f(lam), tilt)
        Pf = [P[q].sum(axis=0) for q in range(4)]
        ndf = dict(x=r0["xi"], **{q: nd_dd[q][0] + nd_dd[q][1] for q in "pmac"})
        gx, gp = W.gaps(ndf, t64 if tilt is not None else None, om)
        res = AW.estimate(Pf, ndf, D, M, om, gx, gp, lam, K, None)
        out[(tag, nm)] = res["head"]["R"]
        print("%s | %-30s R %.4e (%s) R om/g %.3f est %.2e..%.2e" % (tag, nm, res["head"]["R"], res["head"]["field"], res["head"]["R"] * om / gp, *res["estimator_spread"]), flush=True)
ok = True
for tag in ("node 0.01", "node 0.02"):
    rx, rf, re = out[(tag, "x chart")], out[(tag, "warped, hp's float64 h, h'")], out[(tag, "warped, exact h, h' (dd)")]
    verdict = abs(re / rx - 1) < 0.10 and re / rf > 1.10
    print("%s: R(exact)/R(x) = %.3f, R(exact)/R(float64 h) = %.3f -> chart noise limits the float64 chart's radius: %s" % (tag, re / rx, re / rf, verdict))
