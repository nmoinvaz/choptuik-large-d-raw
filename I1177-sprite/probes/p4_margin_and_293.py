"""P4: (a) p_min of the order-130 chain against the margin m = ks - sigma_R, with sigma_R = (D-2)/2 + 2.6 (notes/LARGE_D_BASICS.md 2,
sigma_R = 130.0 at D 256.76, which fixes the constant; the fold at D* = 259.9033 then sits at sigma_R - ks = +1.55, as D3 states);
(b) the order-293 chain's Delta against the ladder fit's prediction across the order-130 fold (I1087-mac/chain/chain_vs_ladder.csv);
a fold of the order-130 size would show as a departure of 0.035*sqrt(D* - D) (#829's a1).
Usage: p4_margin_and_293.py p1_pmin.csv chain_vs_ladder.csv"""
import csv, sys, math
import numpy as np
piv = list(csv.DictReader(open(sys.argv[1])))
c130 = sorted((float(r["D"]), float(r["pivot_min"])) for r in piv if r["order"] == "130")
c293 = sorted((float(r["D"]), float(r["pivot_min"])) for r in piv if r["order"] == "293")
def m(D, ks=130): return ks - ((D - 2) / 2 + 2.6)
print("margin m(D) = 130 - ((D-2)/2 + 2.6):  D=236.13 -> %.2f (D3 table 10.34), 249.01 -> %.2f (3.89), 256.95 -> %.2f (-0.09), 259.9033 -> %.2f (fold: -1.55)" % (m(236.13), m(249.01), m(256.95), m(259.9033)))
print("\nln p_min, order 130 against the order-293 chain at the nearest D (ratio = p293/p130), by margin of order 130:")
print("%8s %7s %12s %12s %9s" % ("D", "m", "p130", "p293", "ln ratio"))
x293 = np.array([d for d, _ in c293]); y293 = np.log([p for _, p in c293])
for D in [237.7, 240.1, 243.0, 245.64, 248.0, 250.17, 252.6, 254.06, 255.77, 256.95, 258.07, 258.9, 259.5, 259.8]:
    d, p = min(c130, key=lambda t: abs(t[0] - D))
    # order-293 value by linear interpolation of ln p between its states (only where bracketed)
    if x293[0] <= d <= x293[-1]:
        q = math.exp(np.interp(d, x293, y293)); print("%8.3f %7.2f %12.3e %12.3e %9.2f" % (d, m(d), p, q, math.log(q / p)))
# slope of ln(p293/p130) against margin
ds = np.array([d for d, _ in c130 if 237.8 <= d <= 259.8]); lr = np.array([np.interp(d, x293, y293) - math.log(p) for d, p in c130 if 237.8 <= d <= 259.8])
for lo, hi in [(237.8, 246), (246, 252), (252, 256.8), (256.8, 259.0), (259.0, 259.8)]:
    s = (ds >= lo) & (ds < hi)
    if s.sum() > 2:
        A = np.vstack([ds[s], np.ones(s.sum())]).T; b = np.linalg.lstsq(A, lr[s], rcond=None)[0]
        print("  d ln(p293/p130)/dD over D %.1f-%.1f (m %.1f..%.1f): %+.2f per unit D (n=%d)" % (lo, hi, m(lo), m(hi), b[0], s.sum()))
# planted control for the slope statement: pure exponential e^{-1.4 D} with the real scatter (0.3 in ln) must not show a trend in local slope
rng = np.random.default_rng(7)
Dr = np.array([d for d, _ in c130 if 240 <= d <= 258])
sl = []
for _ in range(300):
    y = -1.4 * Dr + rng.normal(0, 0.3, len(Dr))
    a = []
    for lo in [240, 246, 252]:
        s = (Dr >= lo) & (Dr < lo + 6); a.append(np.polyfit(Dr[s], y[s], 1)[0])
    sl.append(a[2] - a[0])
print("\nplanted constant slope -1.4 with scatter 0.3 in ln: (slope at 252-258) - (slope at 240-246) = %+.2f +- %.2f" % (np.mean(sl), np.std(sl)))
real = []
for lo in [240, 246, 252]:
    s = [(d, math.log(p)) for d, p in c130 if lo <= d < lo + 6]
    real.append(np.polyfit([a for a, _ in s], [b for _, b in s], 1)[0])
print("real: slope 240-246 %.2f, 246-252 %.2f, 252-258 %.2f -> (252-258) - (240-246) = %+.2f" % (real[0], real[1], real[2], real[2] - real[0]))
print("\n=== (b) order-293 chain's Delta minus the ladder prediction, D 255-263.6 ===")
cv = [r for r in csv.DictReader(open(sys.argv[2])) if r["chain"] == "ks_chain3b"]
print("%9s %12s %10s" % ("D", "chain-pred", "E"))
for r in cv:
    D = float(r["D"])
    if D >= 250: print("%9.4f %+12.3e %10.1e" % (D, float(r["diff"]), float(r["E"])))
