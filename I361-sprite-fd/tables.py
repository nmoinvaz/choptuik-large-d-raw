import json, glob, os, sys
d = os.path.expanduser("~/out361fd/final4")
rows = []
for n in ("P1_D52", "P2_D502", "P3_Dinf"):
    o = json.load(open(f"{d}/{n}.json")); c = o["checks"]; g = lambda x: f"{x:.3g}"
    rows.append([n.split("_")[1], g(o["e"]), str(c["cols"]["n"]), f"{c['cols']['max_ratio_small']:.4f}", g(c["cols"]["max_dist_over_slack"]), g(c["cols"]["sym_diff"]), f"{c['omega']['ratio']:.4f}", g(c["omega"]["quotient_diff"]), f"{max(c['high']['ratios']):.4f}", f"{max(c['wide']['ratios']):.4f}", f"{c['E']['ratio']:.4f}", f"{c['fields']['ratio']:.4f}", g(c["sup"]["ratio"]), g(c["second"]["ratio"]), g(c["round"]["ratio"])])
print("| centre | e | columns | exact/bound (bound < 1) | dist/slack | \\|exact(-mu) - exact(mu)\\| | omega column | omega quotient diff | high | wide | E | fields | sup | second | rounding |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for r in rows: print("| " + " | ".join(r) + " |")
