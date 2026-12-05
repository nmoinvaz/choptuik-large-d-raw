"""62-digit (qd) arithmetic discs against dd arithmetic at the same K = 200 and at K = 300 (#1199)."""
import glob, json, os
R = "/home/sprite/out1199/results/"
rows = ["| D | M | point | chart | R qd (K 200) | R dd (K 200) | qd / dd, same K | R dd (K 300) | R omega / g (qd) | estimator range (qd) |", "|---|---|---|---|---|---|---|---|---|---|"]
for f in sorted(glob.glob(R + "ddq_*.json")):
    q = json.load(open(f))
    ch = "x" if q["xchart"] else "warped"
    tail = "D%s_M%d_%s.json" % (("%g" % q["D"]), q["M"], "xchart" if q["xchart"] else "warped")
    d3 = {r["tag"]: r for r in json.load(open(R + "ddd_" + tail))["rows"]} if os.path.exists(R + "ddd_" + tail) else {}
    d2 = {r["tag"]: r for r in json.load(open(R + "ddd200_" + tail))["rows"]} if os.path.exists(R + "ddd200_" + tail) else {}
    for r in q["rows"]:
        a, b = d2.get(r["tag"]), d3.get(r["tag"])
        rows.append("| %g | %d | %s | %s | %.4e | %s | %s | %s | %.3f | %.2e .. %.2e |" % (q["D"], q["M"], r["tag"], ch, r["head"]["R"], ("%.4e" % a["head"]["R"]) if a else "-",
                    ("%.4f" % (r["head"]["R"] / a["head"]["R"])) if a else "-", ("%.4e" % b["head"]["R"]) if b else "-", r["R_omega_over_gp"], *r["estimator_spread"]))
open("/home/sprite/out1199/tables/QD_discs.md", "w").write("\n".join(rows) + "\n")
print("\n".join(rows))
