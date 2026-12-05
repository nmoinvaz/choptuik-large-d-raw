#!/usr/bin/env python3
"""B11 item (e): fit of the measured cut c13(D) against the table's chord, F1 to F3 of BAR.md.

    python3 -I c13_fit.py c13_points.csv freezing_cut.csv     exits 1 unless F1 holds
    python3 -I c13_fit.py --selftest                         F3: planted piecewise quadratic, and the control that must fail
"""
import csv
import sys

import numpy as np

NODE = 70.114552
BAR = 1e-5   # of c13


def table(path):
    return [(float(r["D"]), float(r["c13"])) for r in csv.DictReader(open(path))]


def chord(nodes, D):
    """freezing_cut.at: piecewise linear, the end segments continued with their slopes"""
    xs, ys = zip(*nodes)
    if D < xs[0]:
        return ys[0] + (ys[1] - ys[0]) / (xs[1] - xs[0]) * (D - xs[0])
    if D > xs[-1]:
        return ys[-1] + (ys[-1] - ys[-2]) / (xs[-1] - xs[-2]) * (D - xs[-1])
    return float(np.interp(D, xs, ys))


def fit(D, c, c0, node=NODE):
    """quadratic each side of the node, continuous at it (value c0), slopes and curvatures free"""
    x = np.asarray(D) - node
    lo, hi = x < 0, x >= 0
    A = np.zeros((len(x), 4))
    A[lo, 0], A[lo, 1] = x[lo], x[lo] ** 2
    A[hi, 2], A[hi, 3] = x[hi], x[hi] ** 2
    w = 1.0 / np.asarray(c)
    p, *_ = np.linalg.lstsq(A * w[:, None], (np.asarray(c) - c0) * w, rcond=None)
    return p, c0 + A @ p


def run(D, c, nodes, quiet=False):
    c0 = dict(nodes)[NODE] if NODE in dict(nodes) else chord(nodes, NODE)
    p, f = fit(D, c, c0)
    res = (np.asarray(c) - f) / np.asarray(c)
    prof = [(d, (cc - chord(nodes, d)) / cc) for d, cc in zip(D, c)]
    ok = float(np.max(np.abs(res))) <= BAR
    if not quiet:
        print("fit: slope/curvature below the node %.4e %.4e, above %.4e %.4e (c13 units per D, D^2)" % tuple(p))
        print("max |measured - fit| / c13 = %.2e (bar %.0e), rms %.2e: %s" % (np.max(np.abs(res)), BAR, np.sqrt(np.mean(res ** 2)),
                                                                           "F1 holds" if ok else "F1 FAILS"))
        for (d, r), e in zip(prof, res):
            print("  D %-9g measured - chord %+.2e c13, measured - fit %+.2e c13" % (d, r, e))
        print("largest chord error: %+.2e c13 at D %g" % max(((r, d) for d, r in prof), key=lambda t: abs(t[0])))
    if not quiet:
        g = global_poly(D, c)
        print("post hoc, one polynomial through all %d points: max |measured - fit| / c13 by degree: %s" % (
            len(D), ", ".join("%d: %.1e" % kv for kv in g.items())))
    return ok, p, res


def global_poly(D, c, degs=(2, 3, 4, 5, 6)):
    """post hoc, not part of F1 to F3: one polynomial of degree d through all points (x = (D - 70.5) / 3), max |residual| / c13"""
    x = (np.asarray(D) - 70.5) / 3.0
    out = {}
    for d in degs:
        co = np.polynomial.polynomial.polyfit(x, np.asarray(c) / np.asarray(c).mean(), d)
        f = np.polynomial.polynomial.polyval(x, co) * np.mean(c)
        out[d] = float(np.max(np.abs(np.asarray(c) - f) / np.asarray(c)))
    return out


def selftest():
    nodes = [(68.0, 1.0369505e-15), (NODE, 9.9133935e-16), (73.0, 9.2996612e-16)]
    D = np.array([68.0, 68.1, 68.5, 69.0, 69.65, 70.0, 70.15, 70.9, 71.5, 72.0, 72.4, 72.8, 73.0])
    c0 = nodes[1][1]
    curv = (-1.2e-19, 2.1e-19)
    x = D - NODE
    c = c0 + np.where(x < 0, -2.16e-17 * x + curv[0] * x * x, -2.16e-17 * x + curv[1] * x * x)
    rng = np.random.default_rng(1)
    c = c * (1 + 1e-7 * rng.standard_normal(len(c)))
    ok, p, res = run(D, c, nodes, quiet=True)
    good = ok and abs(p[3] / curv[1] - 1) < 0.05 and abs(p[1] / curv[0] - 1) < 0.05
    c2 = c.copy()
    c2[8] *= 1 + 5e-5
    bad, _, _ = run(D, c2, nodes, quiet=True)
    print("planted: curvatures recovered %.3e %.3e (truth %.1e %.1e), F1 %s: %s; +5e-5 c13 on one point: F1 %s (must fail)" % (
        p[1], p[3], curv[0], curv[1], ok, "PASS" if good else "FAIL", bad))
    sys.exit(0 if good and not bad else 1)


if __name__ == "__main__":
    if sys.argv[1] == "--selftest":
        selftest()
    pts = [(float(r["D"]), float(r["c13_measured"])) for r in csv.DictReader(open(sys.argv[1]))]
    nodes = table(sys.argv[2])
    pts = sorted(pts + [(NODE, dict(nodes)[NODE])])
    D, c = zip(*pts)
    sys.exit(0 if run(D, c, nodes)[0] else 1)
