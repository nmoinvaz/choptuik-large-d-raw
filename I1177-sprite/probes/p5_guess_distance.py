"""P5: how far from the continuum's Delta is the ladder's starting guess (degree 2 in 1/n, n = D - 2) at the proposed pilot D?
Truth proxy = the degree-7 interpolant of the ladder fit's predictions at the order-293 chain's states (p3's, LOO 1e-13), valid
D 250.1..263.6. Guesses: (A) quadratic in 1/n through the stored direct rows D 250, 300, 360 (the ladder's own recipe, #1087 comment);
(B) the same through D 250, 263, 267 (the rows #1087 added); (C) cubic through D 250, 263, 265.08, 267.
Control: the same code, evaluated at D 263 (a direct value is known there to 1e-22), must give an error of the size #1087's jump
saw; mutation: guess through D 250, 300, 360 with D 300 moved by 1e-6 must change the guess by about that, ~1e-6 * weight.
Usage: p5_guess_distance.py delta_all.csv chain_vs_ladder.csv"""
import csv, sys
import numpy as np
from mpmath import mp, mpf, matrix, lu_solve
mp.dps = 40
rows = [r for r in csv.DictReader(open(sys.argv[1])) if r["kind"] == "direct"]
dv = {round(float(r["D"]), 5): mpf(r["Delta"]) for r in rows}
def guess(Ds, D, shift=None):
    x = [mpf(1) / (mpf(d) - 2) for d in Ds]
    y = [dv[round(d, 5)] + (shift.get(d, 0) if shift else 0) for d in Ds]
    k = len(Ds)
    A = matrix(k, k)
    for i in range(k):
        for j in range(k): A[i, j] = x[i] ** j
    c = lu_solve(A, matrix(y))
    xt = mpf(1) / (mpf(D) - 2)
    return sum(c[j] * xt ** j for j in range(k))
# truth proxy
pts = sorted((float(r["D"]), float(r["Delta_pred"])) for r in csv.DictReader(open(sys.argv[2])) if r["chain"] == "ks_chain3b")
Dp = np.array([a for a, _ in pts]); Yp = np.array([b for _, b in pts])
t = lambda D: (np.asarray(D) - 257.0) / 8.0
f = np.polynomial.chebyshev.Chebyshev.fit(t(Dp), Yp, 7)
print("direct rows used:", sorted(dv))
print("\n%-8s %12s %12s %12s %12s" % ("D", "guess A", "guess B", "guess C", "truth proxy"))
for D in [253.0, 255.0, 257.0, 258.0, 259.0, 259.9, 261.0, 263.0]:
    tr = float(f(t(D)))
    gA = float(guess([250, 300, 360], D)); gB = float(guess([250, 263, 267], D)); gC = float(guess([250, 263, 265.08, 267], D))
    print("%-8.1f  A-truth %+.2e  B-truth %+.2e  C-truth %+.2e  (truth %.12f)" % (D, gA - tr, gB - tr, gC - tr, tr))
# control: at D 263 the truth is the direct row itself
tr263 = float(dv[263.0])
print("\ncontrol at D 263 (truth = the direct row, 1e-22): A - truth %+.2e (the guess the #1087 jump started from)" % (float(guess([250, 300, 360], 263.0)) - tr263))
print("  truth proxy at 263.0 from the interpolant (extrapolated beyond its last state 263.5987? no, inside): %+.2e" % (float(f(t(263.0))) - tr263))
# mutation: move D 300's value by 1e-6, guess at 259.9 must move
g0 = guess([250, 300, 360], 259.9); g1 = guess([250, 300, 360], 259.9, {300: mpf("1e-6")})
print("mutation: D 300's Delta + 1e-6 moves guess A at 259.9 by %+.2e (must be nonzero: the check can fail)" % float(g1 - g0))
