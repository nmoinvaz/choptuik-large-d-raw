import csv, sys
from mpmath import mp, mpf
mp.dps = 30
rows = [r for r in csv.DictReader(open(sys.argv[1])) if r["kind"] == "low"]
deg = int(sys.argv[2]) if len(sys.argv) > 2 else 5
pts = sorted(((1 / (mpf(r["D"]) - 2), mpf(r["Delta"]), float(r["D"]), float(r["M_step"])) for r in rows))
def lag(xs, ys, x):
    t = mpf(0)
    for i in range(len(xs)):
        w = mpf(1)
        for j in range(len(xs)):
            if j != i: w *= (x - xs[j]) / (xs[i] - xs[j])
        t += w * ys[i]
    return t
for k, (x, y, D, ms) in enumerate(pts):
    oth = sorted((p for i, p in enumerate(pts) if i != k), key=lambda p: abs(p[0] - x))[:deg + 1]
    pr = lag([p[0] for p in oth], [p[1] for p in oth], x)
    print(f"D {D:g}  LOO miss {float(y - pr):+.2e}  M step {ms:.1e}  neighbors {sorted(p[2] for p in oth)}")
