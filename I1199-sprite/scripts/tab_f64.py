"""Tables of the float64 discs: warped chart against the x chart at the same points (#1199). usage: tab_f64.py OUTDIR"""
import json
import sys

import numpy as np

R = "/home/sprite/out1199/results/"
out = sys.argv[1]
SETS = [("3.045", 384), ("3.045", 320), ("3.0425", 320), ("3.0425", 384), ("3.04", 320)]
md = []
summ = []
for D, M in SETS:
    w = json.load(open(R + "discsw_D%s_M%d.json" % (D, M)))
    x = json.load(open(R + "discsw_D%s_M%d_A0.json" % (D, M)))
    xr = {r["tag"]: r for r in x["rows"]}
    j96 = None
    try:
        j96 = {r["tag"]: r for r in json.load(open("/home/sprite/out1196/results/discs_D%s.json" % D))["rows"]}
        if json.load(open("/home/sprite/out1196/results/discs_D%s.json" % D))["M"] != M:
            j96 = None
    except Exception:
        pass
    md.append("\n### D %s, M %d (A %.3g, kappa %g, iv %d)\n" % (D, M, w["A"], w["kappa"], w["iv"]))
    md.append("| point | xi | g_x = min(c - x) on xi = const | g_p = min(c - x + omega x_th) | R warped | R x chart (same code, A=0) | R x chart (#1196) | R warped / R x | R_w omega / g_p | R_x omega / g_x |")
    md.append("|---|---|---|---|---|---|---|---|---|---|")
    for r in w["rows"]:
        if r.get("unreachable"):
            continue
        t = r["tag"]
        xx = xr.get(t)
        Rx = xx["head"]["R"] if xx and not xx.get("unreachable") else None
        gx_x = xx["g_x"] if xx and not xx.get("unreachable") else None
        R96 = j96[t]["head"]["R"] if j96 and t in j96 else None
        md.append("| %s | %.6f | %+.3e | %.3e | %.3e | %s | %s | %s | %.3f | %s |" % (
            t, r["xi"], r["g_x"], r["g_p"], r["head"]["R"], ("%.3e" % Rx) if Rx else "march fails (meets x = c)", ("%.3e" % R96) if R96 else "-",
            ("%.1f" % (r["head"]["R"] / Rx)) if Rx else "-", r["R_omega_over_gp"], ("%.3f" % (Rx * xx["omega"] / gx_x)) if Rx else "-"))
    # summary: the smallest R over the points of the band, in each chart; and the median R_w omega / g_p
    rw = [(r["head"]["R"], r["tag"]) for r in w["rows"] if not r.get("unreachable") and r["tag"].startswith(("valley", "left", "right", "xi "))]
    rx = [(r["head"]["R"], r["tag"]) for r in x["rows"] if not r.get("unreachable") and r["tag"].startswith(("valley", "left", "right", "xi "))]
    ratios = [r["R_omega_over_gp"] for r in w["rows"] if not r.get("unreachable") and r["tag"].startswith(("valley", "left", "right", "xi ")) and r["g_p"] > 0]
    ratx = [r["R_omega_over_gx"] for r in x["rows"] if not r.get("unreachable") and r["tag"].startswith(("valley", "left", "right", "xi ")) and r["g_x"] > 0]
    summ.append(dict(D=D, M=M, Rw_min=min(rw), Rx_min=min(rx) if rx else None, n_w=len(rw), n_x=len(rx), gp_min=min(r["g_p"] for r in w["rows"] if not r.get("unreachable")),
                     gx_min=min(r["g_x"] for r in w["rows"] if not r.get("unreachable")), ratio_gp=(min(ratios), float(np.median(ratios)), max(ratios)),
                     ratio_gx=(min(ratx), float(np.median(ratx)), max(ratx)) if ratx else None))
open(out + "/F64_warped_vs_x.md", "w").write("\n".join(md) + "\n")
t = ["| D | M | points in the band, warped / x chart | min g_p (warped) | min g_x on the warped curves (negative: inside the oval) | smallest R, warped chart | smallest R, x chart | R_w omega / g_p: min, median, max | R_x omega / g_x: min, median, max |", "|---|---|---|---|---|---|---|---|---|"]
for s in summ:
    t.append("| %s | %d | %d / %d | %.3e | %+.3e | %.3e (%s) | %s | %.3f, %.3f, %.3f | %s |" % (
        s["D"], s["M"], s["n_w"], s["n_x"], s["gp_min"], s["gx_min"], s["Rw_min"][0], s["Rw_min"][1], ("%.3e (%s)" % s["Rx_min"]) if s["Rx_min"] else "-", *s["ratio_gp"],
        ("%.3f, %.3f, %.3f" % s["ratio_gx"]) if s["ratio_gx"] else "-"))
open(out + "/F64_summary.md", "w").write("\n".join(t) + "\n")
print("\n".join(t))
