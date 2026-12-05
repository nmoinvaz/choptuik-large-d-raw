import json, os
R = "/home/sprite/out1199/results/"
rows = ["| D | M | node | chart | R (f64) | R (dd) | dd / f64 | R omega / g (dd) |", "|---|---|---|---|---|---|---|---|"]
for D, M in (("3.045", 384), ("3.045", 320), ("3.0425", 320), ("3.0425", 384), ("3.04", 320)):
    for ch in ("warped", "xchart"):
        f = R + "ddd_D%s_M%d_%s.json" % (D, M, ch)
        if not os.path.exists(f):
            continue
        j = json.load(open(f))
        for r in j["rows"]:
            if r["tag"].startswith("node"):
                rows.append("| %s | %d | %s | %s | %.4e | %.4e | %.2f | %.3f |" % (D, M, r["tag"][5:], "warped" if ch == "warped" else "x", r["R_f64"], r["head"]["R"], r["head"]["R"] / r["R_f64"], r["R_omega_over_gp"]))
open("/home/sprite/out1199/tables/DD_nodes.md", "w").write("\n".join(rows) + "\n")
print("\n".join(rows))
