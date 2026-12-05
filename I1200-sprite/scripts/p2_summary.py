"""Remaining Part 2 tables for REPORT.md: extra-point pairwise check, identification with a point, fixed-p plants, the p profile,
controls, the issue's derivative table recomputed, and the predictions with the planted selection bias."""
import glob, json, os, sys
sys.path.insert(0, "/home/sprite/out1200/scripts")
sys.argv = [sys.argv[0]]
import numpy as np
import part2 as Q
from make_tables import md, T, R

# (4) pairwise decisive eps + planted check
rows = []
for w in (0.05, 0.1, 0.2, 0.4, 0.7):
    r = json.load(open(f"{R}/p2/extra_{w}_C.json"))
    f, p = r["truths"]["F"], r["truths"]["P"]
    rows.append((w, f"{r['eps_decisive']:.4f}", f"{3 + r['eps_decisive']:.4f}", f"{f['frac_z_ge_10']:.2f}", f"{p['frac_z_ge_10']:.2f}",
                 f"{f['pred_mean']['3.02'] - f['base_pred']['3.02']:+.1e}", f"{f['pred_mean']['3.0'] - f['base_pred']['3.0']:+.3f}"))
open(f"{T}/p2_extra.md", "w").write(md(rows, ["ε_max", "ε* (|F−P| ≥ 1e-5), model C", "D*", "planted F: frac z ≥ 10", "planted P: frac z ≥ 10",
                                               "F refit bias at D 3.02 (planted)", "F refit bias at D 3 (planted)"]))
# (5) withpoint
rows = []
for w in (0.05, 0.1):
    r = json.load(open(f"{R}/p2/withpoint_{w}_C.json"))
    exs = sorted({float(k.split("|")[1]) for k in r["rows"]}, reverse=True)
    for ex in exs:
        c = {T_: r["rows"][f"{T_}|{ex:g}"]["rate"] for T_ in ("F", "P", "Q")}
        rows.append((w, f"{ex:g}", f"{3 + ex:.3f}", f"{c['F']:.2f}", f"{c['P']:.2f}", f"{c['Q']:.2f}", "yes" if min(c.values()) >= 0.9 else "no"))
open(f"{T}/p2_withpoint.md", "w").write(md(rows, ["ε_max", "ε_x", "D_x", "F identified", "P identified", "Q identified", "all ≥ 0.9"]))
# (6) fixed-p plants
rows = []
for f in sorted(glob.glob(f"{R}/p2/plantedP_*_p*.json")):
    r = json.load(open(f))
    rows.append((r["window"], r["p_fixed"], r["K"], f"{r['real_chi2_at_p']:.3g}", r["conf"]["finite"], r["conf"]["power"], r["conf"]["undecided"], f"{r['p_hat_median']:.4f}"))
open(f"{T}/p2_plantedP.md", "w").write(md(rows, ["ε_max", "planted p", "K", "χ² of this curve on the real rows", "→ finite", "→ power", "→ undecided", "median fitted p"]))
# (7) p profile
rows = []
for em, w in (("C", 0.05), ("R", 0.05), ("S", 0.05), ("C", 0.1)):
    f = f"{R}/p2/pprofile_{w}_{em}.json"
    if not os.path.exists(f):
        continue
    r = json.load(open(f))
    prof = {round(x["p"], 3): x for x in r["profile"]}
    rows.append((em, w, r["n"], *[f"{prof[p]['chi2']:.3g} (K {prof[p]['K']})" for p in (0.02, 0.03, 0.05, 0.1, 0.15, 0.2)],
                 f"p = {r['pure']['p']:.4f}, A = {r['pure']['A']:.4f}, χ² {r['pure']['chi2']:.3g}", f"{r['ecker']['residual_at_D3.031']:+.4f}"))
open(f"{T}/p2_pprofile.md", "w").write(md(rows, ["error model", "ε_max", "rows", "χ² at p=0.02", "p=0.03", "p=0.05", "p=0.1", "p=0.15", "p=0.2", "pure A ε^p (K=0), p free", "y − 3.878 ε^0.15 at D 3.031"]))
# (8) controls
rows = []
for m in ("swap", "noerr"):
    r = json.load(open(f"{R}/p2/real_C_mut_{m}.json"))
    base = json.load(open(f"{R}/p2/real_C.json"))
    for w in ("0.05", "0.1"):
        rows.append((m, w, base[w]["verdict"], f"{base[w]['score_finite']:.3g} / {base[w]['score_power']:.3g}", r[w]["verdict"], f"{r[w]['score_finite']:.3g} / {r[w]['score_power']:.3g}"))
open(f"{T}/p2_controls.md", "w").write(md(rows, ["mutation", "ε_max", "verdict, real", "LOO finite / power, real", "verdict, mutated", "LOO finite / power, mutated"]))
# (9) the issue's derivative table
j = json.load(open(f"{R}/p2/real_C.json"))
rows = []
for w in ("0.05", "0.1"):
    F = j[w]["best"]["F"]
    for eps in (0.1, 0.043, 0.034, 0.031):
        if eps > float(w) + 1e-9:
            continue
        h = 1e-6
        yp, ym, y0 = (float(Q.predict(F, np.array([e]), float(w))[0]) for e in (eps + h, eps - h, eps))
        d = (yp - ym) / (2 * h)
        rows.append((w, eps, f"{d:.3f}", f"{np.sqrt(eps) * d:.3f}", f"{eps * d / y0:.4f}"))
open(f"{T}/p2_issue_table.md", "w").write(md(rows, ["fit window ε_max", "ε", "dΔ/dD (best F fit)", "√ε·dΔ/dD", "ε·dΔ/dD/Δ"]))
# (10) predictions with spread
rows = []
for fam in ("F", "P", "Q", "L"):
    for D in ("3.02", "3.01", "3.0"):
        vals = {em: [json.load(open(f"{R}/p2/real_{em}.json"))[w]["pred"][fam][D] for w in ("0.05", "0.1", "0.2", "0.4", "0.7")] for em in ("R", "C", "S")}
        allv = np.array(sum(vals.values(), []))
        res_ = np.array([json.load(open(f"{R}/p2/real_{em}.json"))[w]["pred"][fam][D] for em in ("R", "C", "S") for w in ("0.05", "0.1")])
        rows.append((fam, D, f"{vals['C'][0]:.5f}", f"{vals['C'][1]:.5f}", f"{res_.min():.4f} .. {res_.max():.4f}", f"{allv.min():.4f} .. {allv.max():.4f}"))
open(f"{T}/p2_pred_spread.md", "w").write(md(rows, ["family", "D", "window 0.05, model C", "window 0.1, model C", "spread over R,C,S × windows 0.05, 0.1", "spread over R,C,S × all 5 windows"]))
print("ok")
