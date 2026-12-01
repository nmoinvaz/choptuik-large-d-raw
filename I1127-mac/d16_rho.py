import json, sys
d = json.load(open(sys.argv[1] + "/share_k35.json")); pl = json.load(open(sys.argv[1] + "/planted.json"))
rows = {r["label"]: r for r in d["vectors"]}
pe = {r["seed"]: max(r["E_start"], r["E_end"]) / 1e-5 for r in pl}
den = dict(E_in=pe["node2.a"], E_out=pe["node6.a"], E_hor=max(pe["aS"], rows["seed-aS"]["E_hor"]))
print("denominators per unit |dz|:", {k: f"{v:.3e}" for k, v in den.items()})
print("vector        rho_in    rho_out   rho_hor   verdict (bars 1e-2 BAD, 1e-4 WATCH; post hoc)")
for lab in ["null[48]", "null[49]", "null[50]", "null[51]", "weak[52]", "weak[53]", "weak[54]", "weak[55]", "strong-random0", "random0"]:
    r = rows[lab]; rho = [r[k] / den[k] for k in ("E_in", "E_out", "E_hor")]
    m = max(rho); v = "BAD" if m >= 1e-2 else "WATCH" if m >= 1e-4 else "OK"
    print(f"{lab:14s} {rho[0]:.2e}  {rho[1]:.2e}  {rho[2]:.2e}  {v}")
