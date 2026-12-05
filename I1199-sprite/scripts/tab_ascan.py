import json, sys
R = "/home/sprite/out1199/results/"
out = []
for key, lab in (("D3.045_M384", "D 3.045, M 384"), ("D3.045_M320", "D 3.045, M 320"), ("D3.0425_M320", "D 3.0425, M 320"), ("D3.04_M320", "D 3.04, M 320")):
    j = json.load(open(R + "ascan_%s.json" % key))
    out.append("\n### %s (A0 = %.3g)\n" % (lab, j["A0"]))
    out.append("| xi | A / A0 | A | g_x = min(c - x) on xi = const | g_p (margin) | R | R omega / g_p | R omega / g_x |")
    out.append("|---|---|---|---|---|---|---|---|")
    for r in j["rows"]:
        if r.get("fails"):
            out.append("| %.5f | %.2f | %.3g | march fails: the curve meets x = c | | | | |" % (r["xi"], r["f"], r["A"]))
        else:
            out.append("| %.5f | %.2f | %.3g | %+.3e | %.3e | %.3e | %.3f | %s |" % (r["xi"], r["f"], r["A"], r["g_x"], r["g_p"], r["R"], r["R_om_gp"], ("%.3f" % r["R_om_gx"]) if r["R_om_gx"] else "-"))
open("/home/sprite/out1199/tables/F64_ascan.md", "w").write("\n".join(out) + "\n")
# summary: ratio of the largest to smallest R and of g_p, over the rows with A/A0 in [0.25, 4]
for key in ("D3.045_M384", "D3.045_M320", "D3.0425_M320", "D3.04_M320"):
    j = json.load(open(R + "ascan_%s.json" % key))
    for xi in sorted(set(r["xi"] for r in j["rows"])):
        rr = [r for r in j["rows"] if r["xi"] == xi and not r.get("fails") and 0.2 <= r["f"] <= 4.5]
        Rs = [r["R"] for r in rr]; gps = [r["g_p"] for r in rr]; ratio = [r["R_om_gp"] for r in rr]
        print("%s xi %.5f: A/A0 in [0.25, 4]: g_p %.2e..%.2e (x%.1f), R %.2e..%.2e (x%.1f), R om/g_p %.3f..%.3f" % (key, xi, min(gps), max(gps), max(gps)/min(gps), min(Rs), max(Rs), max(Rs)/min(Rs), min(ratio), max(ratio)))
