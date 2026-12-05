"""D_c and the slope of g at D_c (REPORT.md section 3.4): the accepted fits per window, the u-polynomial at window 3.045, the two-row bracket,
g'(D_c) and g''(D_c) of the LOO-best smooth fit per window.  Output: stdout, results/p1/dc_slope.json, results/p1/dc_summary.txt (run by `python -I scripts/dc_summary.py`)."""
import csv, json, sys
sys.path.insert(0, "/home/sprite/out1200/scripts")
sys.argv = [sys.argv[0]]
import numpy as np
import part1 as P

R = "/home/sprite/out1200/results"
real = {}
for f in ("real_g_3.05.json", "real_g_rest.json"):
    real.update(json.load(open(f"{R}/p1/{f}")))
print(f"{'window':>7s} {'resolved':>8s} {'k':>2s} {'LOO':>7s} {'Dc_best':>14s}  accepted n  min .. max")
allacc = []
for w, r in real.items():
    a = r["Dc_accept"]
    print(f"{w:>7s} {str(r['resolved']):>8s} {r['decide_refit']['S_k']:>2d} {r['decide_refit']['S_loo']:7.3f} {r['Dc_best']:.10f}  {a['n']:3d}  {a['min']:.10f} .. {a['max']:.10f}")
    if r["resolved"]:
        allacc += [x[2] for x in a["list"]]
print("resolved windows: Dc over all accepted fits: min %.10f max %.10f spread %.2e" % (min(allacc), max(allacc), max(allacc) - min(allacc)))
P.VAR[0] = "u"
x, y, sig = P.load_g(3.045)
an = P.analyze_g(x, y, sig, "dd", "hat", fams=("S",))
print("u-polynomial, window 3.045 (n=%d):" % len(x))
for (f, k), v in sorted(an.items()):
    print(f"   k={k} hatLOO={v['loo']:.3g} Dc={v['Dc']:.10f}")
P.VAR[0] = "w"
out = {}
for w in (3.05, 3.0625, 3.075, 3.125):
    x, y, sig = P.load_g(w)
    an = P.analyze_g(x, y, sig, "dd", "hat", fams=("S",))
    k = real[str(w)]["decide_refit"]["S_k"]
    v = an[("S", k)]
    des = P.make_design("S", k, False)
    Dc = v["Dc"]; h = 1e-6
    f = lambda D: float((des(Dc, np.array([D])) @ np.array(v["coef"]))[0])
    s1 = (f(Dc + h) - f(Dc - h)) / (2 * h); s2 = (f(Dc + h) - 2 * f(Dc) + f(Dc - h)) / h ** 2
    out[str(w)] = dict(k=k, Dc=Dc, slope=s1, curv=s2, f_Dc=f(Dc))
    print(w, k, f"Dc={Dc:.10f} g'(Dc)={s1:.6f} g''(Dc)={s2:.4f} g(Dc)={f(Dc):.1e}")
rows = {float(r["D"]): float(r["g"]) for r in csv.DictReader(open(f"{R}/g_table.csv")) if r["use"] == "1"}
g1, g2 = rows[3.043], rows[3.04315]
out["bracket"] = dict(root=3.043 + 0.00015 * (-g1) / (g2 - g1), slope=(g2 - g1) / 0.00015)
print("bracket root", out["bracket"]["root"], "slope between", out["bracket"]["slope"])
json.dump(out, open(f"{R}/p1/dc_slope.json", "w"), indent=1)
