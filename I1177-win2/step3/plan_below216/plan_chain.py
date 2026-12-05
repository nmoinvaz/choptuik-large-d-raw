import csv
import math
import sys

from mpmath import mp, mpf

mp.dps = 60
SP = r"C:\Users\nathan\AppData\Local\Temp\claude\523dfab21076911b\1a0c5d8e-d913-46b1-bc96-29cee8f668ec\scratchpad"
grid = {}
for r in csv.DictReader(open(SP + r"\grid146.csv")):
    grid[round(float(r["D_str"]), 1)] = (mpf(r["Delta_pred"]), float(r["E"]), float(r["F"]), r["central"])
SOLVED = {245.6366177558899: mpf("1.685676920135983106925320333861601737127"),
          228.13125: mpf("1.688846839837873778610112945047632363212"),
          216.13125: mpf("1.691313033268326427860391403972281625552")}


def lagr(srcs, D):
    """degree-2 Lagrange interpolant in x = 1/(D-2) through three (D, Delta) sources"""
    xs = [1 / (mpf(d) - 2) for d, _ in srcs]
    x = 1 / (mpf(D) - 2)
    out = mpf(0)
    for i, (_, v) in enumerate(srcs):
        w = mpf(1)
        for j in range(3):
            if j != i:
                w *= (x - xs[j]) / (xs[i] - xs[j])
        out += w * v
    return out


def dist(srcs, D):
    return float(lagr(srcs, D) - grid[round(D, 1)][0])


def share(D, s):
    return 0.0581 * ((250 - D) / 33.87) ** s


def chain(L, start_srcs, Dmin=146.0, step=0.5):
    srcs = list(start_srcs)
    out = []
    while True:
        three = sorted(srcs, key=lambda t: t[0])[:3]          # the three lowest-D solved states are the nearest to a D below them
        low = three[0][0]
        best = None
        D = round(math.floor((low - 1e-9) / step) * step, 1)
        while D >= Dmin - 1e-9 and D in grid and abs(dist(three, D)) <= L:
            best = D
            D = round(D - step, 1)
        if best is None:
            return out
        out.append((best, [round(x[0], 4) for x in three[::-1]], dist(three, best), grid[best][0]))
        srcs.append((best, grid[best][0]))
        if best <= Dmin + 1e-9:
            return out


if __name__ == "__main__":
    start = [(d, v) for d, v in SOLVED.items()]
    # the guess distance at P3 as a check of the model
    p3_src = [(245.6366177558899, SOLVED[245.6366177558899]), (228.13125, SOLVED[228.13125]), (250.0, mpf("1.68495520594156036499"))]
    print("model check (mm5 predicted -2.960e-8, found -2.977e-8 at P3): using the fit's value at 216.1 as truth")
    for L in (3.0e-8, 1.0e-7):
        print("== L = %.1e" % L)
        c = chain(L, start)
        for D, srcs, d, C in c:
            E = grid[D][1]
            print(f"  D {D:7.1f} sources {srcs} guess - C {d:+.3e}  E {E:.2e}  share(s=1.04..1.13) {share(D,1.04):.3f}..{share(D,1.13):.3f}")
