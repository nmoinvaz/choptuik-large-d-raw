"""Key numbers for REPORT.md, read from the result files.  Writes results/key_numbers.json and prints it."""
import csv, glob, json, numpy as np
R = "/home/sprite/out1200/results"
K = {}
g = [r for r in csv.DictReader(open(f"{R}/g_table.csv")) if r["use"] == "1"]
K["g_rows_used"] = len(g)
K["g_rows_below"] = sum(1 for r in g if float(r["D"]) < 3.0431231)
K["g_D_range"] = [min(float(r["D"]) for r in g), max(float(r["D"]) for r in g)]
Z = {}
for t in ("planted_g",):
    for p in sorted(glob.glob(f"{R}/p1/{t}_*.json")):
        j = json.load(open(p)); w = j["window"]; sm = j["runs"]["S|0"]
        Z[w] = {}
        for zt in (5.0, 6.0):
            Z[w][f"FP_z{int(zt)}"] = {tt: float(np.mean([bool(r[tt]) and r[tt]["ratio"] <= 0.5 and abs(r[tt]["zb"]) >= zt for r in sm])) for tt in ("K32", "KL", "KJ")}
        Z[w]["n_smooth"] = len(sm)
K["planted_g_FP"] = Z
real = {}
for f in ("real_g_3.05.json", "real_g_rest.json"):
    real.update(json.load(open(f"{R}/p1/{f}")))
rs = {}
for w, r in real.items():
    d = r["decide_refit"]
    rs[w] = dict(resolved=r["resolved"], n=r["n"], k=d["S_k"], loo=d["S_loo"], Dc=d["S_Dc"],
                 maxabs_z=max(abs(d[t]["zb"]) for t in ("K32", "KL", "KJ")), min_ratio=min(d[t]["ratio"] for t in ("K32", "KL", "KJ")),
                 any_det_z6=any(d[t]["ratio"] <= 0.5 and abs(d[t]["zb"]) >= 6 for t in ("K32", "KL", "KJ")),
                 any_det_z5=any(d[t]["ratio"] <= 0.5 and abs(d[t]["zb"]) >= 5 for t in ("K32", "KL", "KJ")),
                 limits={t: [r["limits"][t]["plus"], r["limits"][t]["minus"]] for t in ("K32", "KL", "KJ")}, chi2_scale=r["limits"]["KJ"]["scale"])
K["real_g"] = rs
res = [w for w, v in rs.items() if v["resolved"]]
K["real_g_resolved_windows"] = res
K["real_g_limits_min_max"] = {t: [min(min(x for x in rs[w]["limits"][t] if x) for w in res), max(max(x for x in rs[w]["limits"][t] if x) for w in res)] for t in ("K32", "KL", "KJ")}
K["real_g_maxabs_z_resolved"] = max(rs[w]["maxabs_z"] for w in res)
dc = json.load(open(f"{R}/p1/dc_slope.json"))
K["g_slope_at_Dc"] = dc["3.125"]["slope"]; K["g_curv_at_Dc"] = dc["3.125"]["curv"]; K["bracket_root"] = dc["bracket"]["root"]
acc = [x[2] for w in res for x in real[w]["Dc_accept"]["list"]]
K["Dc_central"] = rs["3.125"]["Dc"]; K["Dc_accept_range"] = [min(acc), max(acc)]
K["Dc_planted_sd"] = {w: json.load(open(f"{R}/p1/planted_g_{w}.json"))["table"][0]["Dc_sd"] for w in ("3.05", "3.0625", "3.075", "3.1", "3.125")}
# delta
rd = {}
for em in ("C", "R", "S"):
    j = json.load(open(f"{R}/p1/real_delta_{em}.json"))
    rd[em] = {w: dict(resolved=v["resolved"], k=v["decide"]["S_k"], loo=v["decide"]["S_loo"], maxabs_z=max(abs(v["decide"][t]["zb"]) for t in ("K32", "KL", "KJ")),
                      limits={t: [v["limits"][t]["plus"], v["limits"][t]["minus"]] for t in ("K32", "KL", "KJ")}) for w, v in j.items()}
K["real_delta"] = rd
dp = {}
for p in sorted(glob.glob(f"{R}/p1/planted_delta_*.json")):
    j = json.load(open(p)); sm = j["runs"]["S|0"]
    dp[j["window"]] = {f"FP_z6": {tt: float(np.mean([bool(r[tt]) and r[tt]["ratio"] <= 0.5 and abs(r[tt]["zb"]) >= 6 for r in sm])) for tt in ("K32", "KL", "KJ")}, "base_loo": j["base"]["loo"], "n_smooth": len(sm)}
K["planted_delta_FP"] = dp
json.dump(K, open(f"{R}/key_numbers.json", "w"), indent=1)
print(json.dumps(K, indent=1)[:6000])
