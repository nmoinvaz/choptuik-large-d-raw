import json, glob, os
R = "/home/sprite/out1199/results/"
rows = ["| control | state | steps | worst relative error at node 0.02 | bar | verdict |", "|---|---|---|---|---|---|"]
for f in sorted(glob.glob(R + "chain_D*.json")):
    j = json.load(open(f))
    rows.append("| f64 chain along hp's plan, mutate=%s | D %g M %d | %d | %.2e | %.0e | %s |" % (j["mutate"], j["D"], j["M"], j["steps"], j["worst"], j["bar"], "pass" if j["worst"] <= j["bar"] else "fails (as a mutation must)" if j["mutate"] != "none" else "FAIL"))
for f in sorted(glob.glob(R + "chaindd_D*.json")):
    j = json.load(open(f))
    w = j["worst"]
    rows.append("| dd chain (K %d) along hp's plan, mutate=%s | D %g M %d | %d | %s | %.0e | %s |" % (j["K"], j["mutate"], j["D"], j["M"], j["steps"], "%.2e" % w if w == w else "nan (non-finite)", j["bar"], "pass" if (w == w and w <= j["bar"]) else "fails (as a mutation must)" if j["mutate"] != "none" else "FAIL"))
for f in sorted(glob.glob(R + "march_D*.json")):
    j = json.load(open(f))
    rows.append("| DOP853 march in the designed warp (A %.3g), mutate=%s | D %g M %d | - | %.2e | %.1e | %s |" % (j["A"], j["mutate"], j["D"], j["M"], j["worst"], j["bar"], "pass" if j["worst"] <= j["bar"] else "fails (as a mutation must)" if j["mutate"] != "none" else "FAIL"))
open("/home/sprite/out1199/tables/P1_controls.md", "w").write("\n".join(rows) + "\n")
print("\n".join(rows))
