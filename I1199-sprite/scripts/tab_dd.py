"""Tables of the double-double discs: warped against x chart at the same points (#1199). usage: tab_dd.py OUTDIR"""
import json, os, sys
import numpy as np
R = "/home/sprite/out1199/results/"
out = sys.argv[1]
md, summ = [], []
for D, M in (("3.045", 384), ("3.045", 320), ("3.0425", 320), ("3.0425", 384), ("3.04", 320)):
    fw, fx = R + "ddd_D%s_M%d_warped.json" % (D, M), R + "ddd_D%s_M%d_xchart.json" % (D, M)
    if not (os.path.exists(fw) and os.path.exists(fx)):
        continue
    w, x = json.load(open(fw)), json.load(open(fx))
    xr = {r["tag"]: r for r in x["rows"]}
    md.append("\n### D %s, M %d (dd arithmetic, K 300, dd states)\n" % (D, M))
    md.append("| point | xi | g_x | g_p | R warped (dd) | R x chart (dd) | R warped / R x | R_w omega / g_p | R_x omega / g_x | R warped dd / f64 | R x chart dd / f64 |")
    md.append("|---|---|---|---|---|---|---|---|---|---|---|")
    ratw, ratx, rr = [], [], []
    for r in w["rows"]:
        xx = xr.get(r["tag"])
        Rx = xx["head"]["R"] if xx else None
        md.append("| %s | %.6f | %+.3e | %.3e | %.3e | %s | %s | %.3f | %s | %.2f | %s |" % (
            r["tag"], r["xi"], r["g_x"], r["g_p"], r["head"]["R"], ("%.3e" % Rx) if Rx else "-", ("%.1f" % (r["head"]["R"] / Rx)) if Rx else "-", r["R_omega_over_gp"],
            ("%.3f" % xx["R_omega_over_gx"]) if xx else "-", r["head"]["R"] / r["R_f64"], ("%.2f" % (Rx / xx["R_f64"])) if xx else "-"))
        if not r["tag"].startswith("node"):
            ratw.append(r["R_omega_over_gp"])
            if xx:
                ratx.append(xx["R_omega_over_gx"])
                rr.append(r["head"]["R"] / Rx)
    summ.append((D, M, min(ratw), float(np.median(ratw)), max(ratw), (min(ratx), float(np.median(ratx)), max(ratx)) if ratx else None, (min(rr), max(rr)) if rr else None,
                 min(r["head"]["R"] for r in w["rows"] if not r["tag"].startswith("node")), min((r["head"]["R"] for r in x["rows"] if not r["tag"].startswith("node")), default=None)))
open(out + "/DD_warped_vs_x.md", "w").write("\n".join(md) + "\n")
t = ["| D | M | R_w omega/g_p over the band points: min, median, max | R_x omega/g_x: min, median, max | R_w / R_x: min .. max | smallest R, warped (dd) | smallest R, x chart (dd) |", "|---|---|---|---|---|---|---|"]
for s in summ:
    t.append("| %s | %d | %.3f, %.3f, %.3f | %s | %s | %.3e | %s |" % (s[0], s[1], s[2], s[3], s[4], ("%.3f, %.3f, %.3f" % s[5]) if s[5] else "-", ("%.1f .. %.1f" % s[6]) if s[6] else "-", s[7], ("%.3e" % s[8]) if s[8] else "-"))
open(out + "/DD_summary.md", "w").write("\n".join(t) + "\n")
print("\n".join(t))
