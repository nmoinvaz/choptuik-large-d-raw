"""P6: the pilot's bar B1, |Delta_direct - Delta_pred| <= E + err_sum (E from hp/i1087/predict.py, err_sum ~ 2e-20 at M 32/48 solves),
applied to stand-ins that must fail it, before any solve exists. Stand-ins: (a) the order-130 chain rows of delta_all.csv nearest
the three pilot D; (b) the order-293 chain's states nearest them (chain_vs_ladder.csv); (c) the prediction itself shifted by +1e-18
(#1087's shift control) and by 0 (must pass). Usage: p6_bar_dryrun.py delta_all.csv chain_vs_ladder.csv p3_band_vs_ladder.csv pred_band40.csv"""
import csv, sys
import numpy as np
da, cv, p3, pr = sys.argv[1:5]
pred = {round(float(r["D"]), 4): (float(r["E"])) for r in csv.DictReader(open(pr))}
PD = sorted(pred)
ERR_SUM = 2.4e-20          # the largest err_sum of #1087's three solves (D 267)
print("%-9s %-34s %12s %10s %10s %s" % ("pilot D", "stand-in", "|dev|", "bar", "|dev|/bar", "verdict"))
b3 = np.loadtxt(p3, delimiter=",", skiprows=1)
for D in PD:
    bar = pred[D] + ERR_SUM
    i = np.argmin(np.abs(b3[:, 0] - D)); d = abs(b3[i, 1])
    print("%-9.4f %-34s %12.3e %10.2e %10.1e %s" % (D, "order-130 row at D %.4f" % b3[i, 0], d, bar, d / bar, "BAD" if d > bar else "ok"))
rows = [r for r in csv.DictReader(open(cv)) if r["chain"] == "ks_chain3b"]
for D in PD:
    bar = pred[D] + ERR_SUM
    r = min(rows, key=lambda r: abs(float(r["D"]) - D)); d = abs(float(r["diff"]))
    print("%-9.4f %-34s %12.3e %10.2e %10.1e %s" % (D, "order-293 state at D %.4f" % float(r["D"]), d, bar, d / bar, "BAD" if d > bar else "ok"))
for D in PD:
    bar = pred[D] + ERR_SUM
    for sh, name in ((1e-18, "prediction + 1e-18 (mutation)"), (0.0, "prediction itself (must pass)")):
        print("%-9.4f %-34s %12.3e %10.2e %10.1e %s" % (D, name, abs(sh), bar, abs(sh) / bar, "BAD" if abs(sh) > bar else "ok"))
