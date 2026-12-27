"""forecast6.py D...: the period, M (14.5 periods), points, peak memory and hours of a chain walk at lower D, from the six rows D 9.5 to 7 in st/p5_points.jsonl.
Delta (= the period) by the quintic through the six nearest rows in ln(D - 3); points, GB and seconds by straight lines in ln(period) fitted to the six rows (an extrapolation, so weak)."""
import json, sys
import numpy as np
R = sorted((json.loads(l) for l in open("st/p5_points.jsonl")), key=lambda r: -float(r["D"]))
D = np.array([float(r["D"]) for r in R]); P = np.array([float(r["Delta"]) for r in R]); x = np.log(D - 3)
c = np.polyfit(x, P, 5)
fit = lambda y: np.polyfit(np.log(P), np.log(y), 1)
N, GB, S, M = (np.array([r[k] for r in R], float) for k in ("N", "GB", "seconds_all", "M"))
fN, fG, fS, fM = fit(N), fit(GB), fit(S), fit(M)
print("| D | period | M at 14.5 periods | M by the fit of D 9.5-7 | points | peak GB | hours (rows of 6 threads) |\n|---|---|---|---|---|---|---|")
for d in map(float, sys.argv[1:]):
    p = np.polyval(c, np.log(d - 3)); m = 4 * round(14.5 * p / 4) + 1
    print(f"| {d} | {p:.2f} | {m} | {np.exp(np.polyval(fM, np.log(p))):.0f} | {np.exp(np.polyval(fN, np.log(p))):.0f} | {np.exp(np.polyval(fG, np.log(p))):.1f} | {np.exp(np.polyval(fS, np.log(p))) / 3600:.2f} |")
if "--check" in sys.argv: pass
