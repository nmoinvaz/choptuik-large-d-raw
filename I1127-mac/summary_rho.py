import json, sys
o = sys.argv[1]
t = json.load(open(o + "/tail_k127.json")); mid = t["mid"]
rows = {r["label"]: r for r in t["vectors"] if r["eps"] == mid}
den = dict(E_in=rows["seed-node2.a"]["E_in"], E_out=rows["seed-node6.a"]["E_out"], E_hor=rows["seed-aS"]["E_hor"])
def rho(r): return [r[k] / den[k] for k in ("E_in", "E_out", "E_hor")]
band = [l for l, r in rows.items() if r["band"] in ("null", "weak")]
mx = [max(rho(rows[l])[i] for l in band) for i in range(3)]
print("D23 band vectors", len(band), "max rho in/out/hor", [f"{v:.2e}" for v in mx])
for l in ("strong-near", "random0", "random1", "random2"):
    print(l, [f"{v:.2e}" for v in rho(rows[l])])
Kb = [rows[l]["K"] for l in band]; Kr = [rows[l]["K"] for l in ("random0", "random1", "random2")]
print("D23 K per unit: band min/max", f"{min(Kb):.2e} {max(Kb):.2e}", "random", [f"{v:.2e}" for v in Kr])
print("D23 seeds E per unit in/out/hor", {k: f"{v:.3e}" for k, v in den.items()})
d = json.load(open(o + "/share_k35.json")); pl = json.load(open(o + "/planted.json"))
r16 = {r["label"]: r for r in d["vectors"]}
pe = {r["seed"]: max(r["E_start"], r["E_end"]) / 1e-5 for r in pl}
den16 = dict(E_in=pe["node2.a"], E_out=pe["node6.a"], E_hor=max(pe["aS"], r16["seed-aS"]["E_hor"]))
b16 = [l for l in r16 if l.startswith(("null", "weak"))]
mx16 = [max(r16[l][k] / den16[k] for l in b16) for k in ("E_in", "E_out", "E_hor")]
print("D16 band", len(b16), "max rho", [f"{v:.2e}" for v in mx16])
rr = [max(r16[l][k] / den16[k] for l in ("random0", "random1", "random2")) for k in ("E_in", "E_out", "E_hor")]
print("D16 random max rho", [f"{v:.2e}" for v in rr], "min", [f"{min(r16[l][k] / den16[k] for l in ('random0','random1','random2')):.2e}" for k in ("E_in","E_out","E_hor")])
print("D16 K band", f"{min(r16[l]['K'] for l in b16):.2e} {max(r16[l]['K'] for l in b16):.2e}", "random", [f"{r16[l]['K']:.2e}" for l in ("random0","random1","random2")])
