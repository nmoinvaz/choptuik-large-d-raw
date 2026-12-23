"""predicted phase steps of a finer grid, from a quadratic fit of r1 over converged tune records.
usage: plan_grid.py rec.json... (>= 6); prints the layout with the smallest largest step"""
import json
import math
import sys
import numpy as np

recs = [json.load(open(f)) for f in sys.argv[1:]]
X = np.array([[float(r["A"]) - 3.4968479, float(r["w"]) - 0.1987000] for r in recs])
y = np.array([complex(float(r["r1"][0]), float(r["r1"][1])) * 1e23 for r in recs])
basis = lambda a, b: [1, a, b, a * a, a * b, b * b]
c = np.linalg.lstsq(np.array([basis(a, b) for a, b in X]), y, rcond=None)[0]
print(len(recs), "records; largest fit residual / 1e-23:", "%.2e" % max(abs(np.array([basis(a, b) for a, b in X]) @ c - y)))
r = lambda a, b: np.dot(basis(a, b), c)
step = lambda p, q: abs(math.degrees(math.atan2((r(*q) * np.conj(r(*p))).imag, (r(*q) * np.conj(r(*p))).real)))
best = None
for dA in (0.008, 0.010, 0.012):
    for dw in (0.006, 0.008, 0.010, 0.012):
        for s in (0.3, 0.4, 0.5, 0.6, 0.7):
            for t in (0.3, 0.4, 0.5, 0.6, 0.7):
                xs, ys = [-s * dA - dA, -s * dA, (1 - s) * dA], [-t * dw, (1 - t) * dw]
                worst = max([step((x, ys[0]), (x, ys[1])) for x in xs]
                            + [step((xs[i], w), (xs[i + 1], w)) for i in (0, 1) for w in ys])
                if best is None or worst < best[0]:
                    best = (worst, dA, dw, 3.4968479 - (s + 1) * dA, 0.1987000 - t * dw)
print("largest step %.1f deg: dA %g dw %g A0 %.4f w0 %.4f" % best)
