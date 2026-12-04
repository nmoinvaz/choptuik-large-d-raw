"""P3: the band's rows of delta_all.csv against the ladder fit's prediction of Delta (direct full solves at D 250..20000,
I1098-mac-a ladder records; predictions from I1087-mac/predict). Track C and the ladder share no code or data, so this is
a check of the 'weak pivot' err independent of the one that calibrated it (#805: track C).
Delta_pred at the 139 band rows comes from a degree-DEG polynomial in D through the 77 predictions the ladder fit made at
stored states (D 250.1..263.6); its leave-one-out error is printed first (control).
Usage: p3_err_vs_ladder.py RAWDIR delta_all.csv p1_pmin.csv"""
import csv, sys, os, math
import numpy as np
from mpmath import mp, mpf
mp.dps = 50
RAW, CSV, PIV = sys.argv[1:4]
DEG = 7
pts = {}
for rel in ["I1087-mac/chain/chain_vs_ladder.csv"]:   # carries each state's D to full precision (pred_*.csv round D to 1e-7)
    for r in csv.DictReader(open(os.path.join(RAW, rel))):
        if "D" in r and "Delta_pred" in r:
            pts[round(float(r["D"]), 9)] = mpf(r["Delta_pred"])
Ds = np.array(sorted(pts)); Y = np.array([float(pts[d]) for d in sorted(pts)])
print("predictions used: %d, D %.4f..%.4f" % (len(Ds), Ds[0], Ds[-1]))
t0, w = 257.7, 8.0
def tt(D): return (np.asarray(D) - t0) / w
def pfit(x, y, deg): return np.polynomial.chebyshev.Chebyshev.fit(tt(x), y, deg)
# interpolant is kept to float64 only for D-differences >= 1e-12; Delta ~ 1.68
f = pfit(Ds, Y, DEG)
loo = []
for i in range(len(Ds)):
    m = np.ones(len(Ds), bool); m[i] = False
    g = pfit(Ds[m], Y[m], DEG)
    loo.append(abs(g(tt(Ds[i])) - Y[i]))
print("interpolant degree %d: in-sample max |resid| %.2e, leave-one-out max %.2e, median %.2e" % (
    DEG, np.max(np.abs(f(tt(Ds)) - Y)), max(loo), np.median(loo)))
# real rows
rows = list(csv.DictReader(open(CSV)))
band = [r for r in rows if 253.0 <= float(r["D"]) <= 260.0 and r["kind"] == "chain_fit"]
print("\nband chain_fit rows D 253-260: %d (weak pivot %d, fits extrapolated %d)" % (
    len(band), sum(r["err_kind"] == "weak pivot" for r in band), sum(r["err_kind"] == "fits extrapolated" for r in band)))
piv = {}
for r in csv.DictReader(open(PIV)):
    if r["order"] == "130": piv[round(float(r["D"]), 6)] = float(r["pivot_min"])
res = []
for r in band:
    D = float(r["D"]); dev = float(mpf(r["Delta"])) - f(tt(D)); e = float(r["err"])
    p = piv.get(round(D, 6))
    res.append((D, dev, e, p, r["err_kind"]))
res = np.array([(a, b, c, (d if d else np.nan)) for a, b, c, d, _ in res]); kinds = [x[4] for x in
      [(0, 0, 0, 0, r["err_kind"]) for r in band]]
dev = res[:, 1]; err = res[:, 2]; p = res[:, 3]
ratio = np.abs(dev) / err
print("\n|row Delta - ladder prediction| / row err, over the %d band rows:" % len(band))
for lo, hi in [(253, 255), (255, 257), (257, 258.5), (258.5, 259.5), (259.5, 259.9), (259.9, 260.0)]:
    m = (res[:, 0] >= lo) & (res[:, 0] < hi)
    if m.sum(): print("  D %.1f-%.1f: n=%3d  |dev| %.2e..%.2e  err %.2e..%.2e  max ratio %.3f  min ratio %.2e" % (
        lo, hi, m.sum(), np.abs(dev[m]).min(), np.abs(dev[m]).max(), err[m].min(), err[m].max(), ratio[m].max(), ratio[m].min()))
print("  all: max ratio %.3f at D %.4f; rows with ratio > 1: %d" % (ratio.max(), res[np.argmax(ratio), 0], int((ratio > 1).sum())))
big = ratio > 1
for i in np.where(big)[0][:10]:
    print("   NOT covered: D %.4f dev %.3e err %.3e kind %s" % (res[i, 0], dev[i], err[i], band[i]["err_kind"]))
# the K-halved mutation of #806, but against the ladder
wpm = np.array([r["err_kind"] == "weak pivot" for r in band])
print("\nmutation K halved (err of 'weak pivot' rows halved): rows with ratio > 1: %d (must be > 0)" % int((np.abs(dev[wpm]) > err[wpm] / 2).sum()))
print("  'weak pivot' rows only: max ratio %.3f, min %.2e, median %.2e" % (ratio[wpm].max(), ratio[wpm].min(), np.median(ratio[wpm])))
# law |dev| p_min = K'?
m = wpm & np.isfinite(p)
v = np.abs(dev[m]) * p[m]
print("\n|Delta_row - ladder| * p_min over %d weak-pivot rows (the #805 law against the ladder): min %.2e max %.2e; K/2 = 2.2e-37" % (m.sum(), v.min(), v.max()))
for lo, hi in [(253, 255), (255, 257), (257, 258.5), (258.5, 259.5), (259.5, 259.9)]:
    mm = m & (res[:, 0] >= lo) & (res[:, 0] < hi)
    if mm.sum(): print("   D %.1f-%.1f: |dev|*p_min %.2e..%.2e (n=%d)" % (lo, hi, (np.abs(dev[mm]) * p[mm]).min(), (np.abs(dev[mm]) * p[mm]).max(), mm.sum()))
# signed departure sketch
print("\nsigned departure Delta_row - Delta_ladder at selected D:")
for D0 in [253.07, 254.6, 255.05, 256.95, 258.0, 258.5, 259.0, 259.5, 259.8, 259.8994]:
    i = np.argmin(np.abs(res[:, 0] - D0)); print("  D %.4f  dev %+.3e  err %.1e  (%s)" % (res[i, 0], dev[i], err[i], band[i]["err_kind"]))
np.savetxt(os.path.join(os.path.dirname(os.path.abspath(__file__)), "p3_band_vs_ladder.csv"), np.c_[res[:, 0], dev, err, p, ratio],
           delimiter=",", header="D,row_minus_ladder,err,pmin,ratio", comments="")
