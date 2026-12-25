"""stage 1 forecast: Delta of the fifth from D 45 to 30 by a fit in 1/(D-2) through D 45 to 54, next to the fourth's"""
import csv, json, sys
import numpy as np
S = "/home/nathan/Source/choptuik-1326s5/hp/data/"
five = {}
for r in csv.DictReader(open(S + "solutions_all_D.csv")):
    if r["solution"] == "5" and r["D"] != "inf" and 45 <= float(r["D"]) <= 54:
        five[float(r["D"])] = float(r["Delta"])
four = {float(r["D"]): float(r["Delta"]) for r in csv.DictReader(open(S + "fourth_solution_low.csv")) if r["grade"] == "value"}
print("fifth rows used:", sorted(five))
Ds = np.array(sorted(five)); y = np.array([five[d] for d in Ds]); x = 1 / (Ds - 2)
for deg in (3, 4, 5):
    c = np.polyfit(x, y, deg)
    res = y - np.polyval(c, x)
    print(f"deg {deg}: rms residual {np.sqrt(np.mean(res**2)):.1e}")
cs = {deg: np.polyfit(x, y, deg) for deg in (3, 4, 5)}
print(f"{'D':>5} {'fifth d3':>11} {'fifth d4':>11} {'fifth d5':>11} {'fourth':>11} {'slope d4 (dDelta/dx)':>20}")
for D in (45, 40, 35, 32, 30, 28, 25, 20):
    xx = 1 / (D - 2)
    f4 = four.get(float(D))
    sl = np.polyval(np.polyder(cs[4]), xx)
    print(f"{D:5d} " + " ".join(f"{np.polyval(cs[d], xx):11.6f}" for d in (3, 4, 5)) + f" {'' if f4 is None else f'{f4:11.6f}':>11} {sl:20.3f}")
