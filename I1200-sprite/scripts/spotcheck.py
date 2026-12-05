"""f64 against la.lstsq (double-double) on planted smooth realizations: the fitted curve at the data and the hat-LOO, PROTOCOL.md."""
import sys, json
sys.path.insert(0, "/home/sprite/out1200/scripts")
sys.argv = [sys.argv[0]]
import numpy as np
import part1 as P
import part2 as Q

out = {}
for w in (3.05, 3.075, 3.125):
    x, y, sig = P.load_g(w)
    an = P.analyze_g(x, y, sig, "dd", "refit", fams=("S",))
    sm = min((v for (f, k), v in an.items() if f == "S"), key=lambda v: v["loo"])
    des = P.make_design("S", sm["k"], False)
    base = des(sm["Dc"], x) @ np.array(sm["coef"])
    rng = np.random.default_rng(11)
    dmax, lmax, dcmax = 0.0, 0.0, 0.0
    for r in range(20):
        yy = base + sig * rng.standard_normal(len(x))
        a1 = P.analyze_g(yy=None, x=x, y=yy, sig=sig, backend="f64", loo="hat", fams=("S",)) if False else P.analyze_g(x, yy, sig, "f64", "hat", fams=("S",))
        a2 = P.analyze_g(x, yy, sig, "dd", "hat", fams=("S",))
        for key in a1:
            if key not in a2:
                continue
            d1 = P.make_design("S", key[1], False)
            c1 = d1(a1[key]["Dc"], x) @ np.array(a1[key]["coef"])
            c2 = d1(a2[key]["Dc"], x) @ np.array(a2[key]["coef"])
            dmax = max(dmax, float(np.max(np.abs(c1 - c2)) / np.max(np.abs(yy))))
            lmax = max(lmax, abs(a1[key]["loo"] - a2[key]["loo"]) / a2[key]["loo"])
            dcmax = max(dcmax, abs(a1[key]["Dc"] - a2[key]["Dc"]))
    out[f"g{w}"] = dict(max_rel_curve_diff=dmax, max_rel_loo_diff=lmax, max_Dc_diff=dcmax)
# Part 2: F and P families on the window 0.2
eps, y, sig = Q.load(0.2, "C")
for fam, K in (("F", 4), ("P", 3), ("Q", 2), ("L", 4)):
    r2 = Q.fit_family(fam, K, 2 if fam == "L" else None, eps, y, sig, 0.2, "dd", "hat")
    r1 = Q.fit_family(fam, K, 2 if fam == "L" else None, eps, y, sig, 0.2, "f64", "hat")
    if r1 and r2:
        c1 = Q.predict(r1, eps, 0.2); c2 = Q.predict(r2, eps, 0.2)
        out[f"p2_{fam}{K}"] = dict(max_rel_curve_diff=float(np.max(np.abs(c1 - c2)) / np.max(np.abs(y))), loo_rel=abs(r1["loo"] - r2["loo"]) / r2["loo"], cond=r1["cond"])
print(json.dumps(out, indent=1))
json.dump(out, open("/home/sprite/out1200/results/p1/spotcheck_f64_vs_dd.json", "w"), indent=1)

# hat-matrix LOO (D_c fixed at the full-data optimum) against the refit LOO (every parameter, D_c too) on 20 planted realizations, window 3.05 (PROTOCOL.md)
x, y, sig = P.load_g(3.05)
an = P.analyze_g(x, y, sig, "dd", "refit", fams=("S",))
sm = min((v for (f, k), v in an.items() if f == "S"), key=lambda v: v["loo"])
base = P.make_design("S", sm["k"], False)(sm["Dc"], x) @ np.array(sm["coef"])
rng = np.random.default_rng(21)
agree_k, agree_det, ratios = 0, 0, []
for r in range(20):
    yy = base + sig * rng.standard_normal(len(x))
    dh = P.decide(P.analyze_g(x, yy, sig, "f64", "hat"), z=6.0)
    dr = P.decide(P.analyze_g(x, yy, sig, "f64", "refit"), z=6.0)
    agree_k += int(dh["S_k"] == dr["S_k"])
    agree_det += int(all((dh[t]["det"] if dh[t] else False) == (dr[t]["det"] if dr[t] else False) for t in ("K32", "KL", "KJ")))
    ratios.append(dh["S_loo"] / dr["S_loo"])
out["hat_vs_refit_g3.05"] = dict(n=20, same_best_k=agree_k, same_detection_flags=agree_det, S_loo_ratio_hat_over_refit_median=float(np.median(ratios)))
print(json.dumps(out["hat_vs_refit_g3.05"]))
json.dump(out, open("/home/sprite/out1200/results/p1/spotcheck_f64_vs_dd.json", "w"), indent=1)
