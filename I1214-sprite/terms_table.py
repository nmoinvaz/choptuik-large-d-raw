"""Compact table from terms.json (active terms >= 0.1 of the largest in their equation) -> terms_table.md"""
import json
rows = json.load(open("terms.json"))
out = ["| D | peak | x | c/x | g = eps(a^2-1) | A1/A2 | A3/A2 | p-eq active | m-eq active |", "|---|---|---|---|---|---|---|---|---|"]
for D, r in rows.items():
    for f, q in r["peaks"].items():
        pa = ",".join(k for k, v in sorted(q["P"].items()) if abs(v) >= 0.1)
        ma = ",".join(k for k, v in sorted(q["Mt"].items()) if abs(v) >= 0.1)
        out.append("| %s | %s | %.4f | %.2f | %.3f | %+.2f | %.2f | %s | %s |" % (D, f, q["x"], q["c_over_x"], q["g"], q["A1_over_A2"], q["A3_over_A2"], pa, ma))
open("terms_table.md", "w").write("\n".join(out) + "\n")
print("\n".join(out))
