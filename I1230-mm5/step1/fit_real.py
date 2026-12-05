"""#1230 step 3: leave D 1000 out, fit each coordinate across D, predict D 1000, compare with the stored coordinate.
  ~/venv-i1157/bin/python -I fit_real.py coords_all.json V_D1000.json --out=fit_real.json [--target=1000]
Per coordinate i: the fitted D are those where avail[i] holds, minus the target. Degree by leave-one-out (fitlib.fit). Reports
a_i = predicted - stored, three error bars (loo_nbr, loo_rms, spread: which one the planted test showed valid is named in
REPORT.md), the LOO error at every fitted D, and w.a = sum_i w_i a_i with w = V^T e_Delta (|w| = 3.8e-5).
A coordinate with fewer than 3 fitted D has no fit; it is listed with its stored value only (a_i taken as unknown).
--preview marks the output as a code-path check, not a result."""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mpmath as mp
import fitlib as fl

mp.mp.dps = 150
pos = [a for a in sys.argv[1:] if not a.startswith("--")]
arg = lambda n, d: next((a.split("=", 1)[1] for a in sys.argv if a.startswith(f"--{n}=")), d)
T = int(arg("target", "1000"))
cj = json.load(open(pos[0]))
V = json.load(open(pos[1]))
w = [mp.mpf(s) for s in V["w"]]
Ds = cj["Ds"]
rows, wa, wa_fit_only = [], mp.mpf(0), mp.mpf(0)
loo_tab = {}
for k in range(24):
    fitD = [D for D in Ds if D != T and cj["avail"][k][str(D)]]
    ys = [mp.mpf(cj["c"][str(D)][k]) for D in fitD]
    stored = mp.mpf(cj["c"][str(T)][k])
    if len(fitD) < 3:
        rows.append(dict(k=k, n=len(fitD), note="no fit"))
        continue
    r = fl.fit(fitD, ys, targets=(T,))
    p = r["pred"][T]
    a = p["pred"] - stored
    wa += w[k] * a
    loo_tab[k] = [(D, mp.nstr(e, 40)) for D, e in r["loo"]]
    rows.append(dict(k=k, n=len(fitD), degree=r["degree"], stored=mp.nstr(stored, 12), pred=mp.nstr(p["pred"], 12),
                     a=mp.nstr(a, 40), loo_nbr=mp.nstr(p["loo_nbr"], 4) if p["loo_nbr"] is not None else None,
                     loo_rms=mp.nstr(r["loo_rms"], 4), spread=mp.nstr(p["spread"], 4), w=mp.nstr(w[k], 4),
                     wa=mp.nstr(w[k] * a, 4), nbrs=p["nbrs"], by_degree={d: mp.nstr(v[0], 3) for d, v in r["by_degree"].items()}))
print(f"{'k':>2s} {'n':>3s} {'deg':>3s} {'stored':>14s} {'a = pred-stored':>16s} {'loo_nbr':>10s} {'loo_rms':>10s} {'spread':>10s} {'w':>10s} {'w*a':>10s}")
for r in rows:
    if "note" in r:
        print(f"{r['k']:2d} {r['n']:3d}   no fit")
        continue
    print(f"{r['k']:2d} {r['n']:3d} {r['degree']:3d} {r['stored']:>14s} {mp.nstr(mp.mpf(r['a']), 6):>16s} {str(r['loo_nbr']):>10s} {r['loo_rms']:>10s} {r['spread']:>10s} {r['w']:>10s} {r['wa']:>10s}")
print(f"w.a = {mp.nstr(wa, 6)}   (target 1e-25; #1129's start 6.8e-16; ladder fit's Delta E 5.9e-24)")
json.dump(dict(preview="--preview" in sys.argv, target=T, rows=rows, wa=mp.nstr(wa, 10), loo=loo_tab), open(arg("out", "fit_real.json"), "w"), indent=1)
