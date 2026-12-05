#!/usr/bin/env python3
"""#1203: how smooth is Ecker et al.'s published gamma(D) near D 3.1? A leave-one-out cubic interpolation of GammaList.dat.

    python3 -I ecker_noise.py ECKER_CLONE/complete_data/GammaList.dat [--selftest] [--mutate=linear|nodetect]

ECKER_CLONE is a clone of github.com/EckerChristian/CriticalSpacetimeCrystal at f002d0af1680abb967e694a121cb2a8de2984b5d (read only; nothing of it is run).
Each interior point is predicted from its two neighbours on each side by cubic Lagrange interpolation. The residual (published minus
predicted) is the point's scatter about a smooth curve plus the neighbours' (amplification = root sum of squared Lagrange weights, ~1).
Only points whose four neighbours span at most 0.006 in D are used (D 3.103 to 3.133; past that the list is 0.005 apart and the cubic's own error is 1e-8 and up).
D 3.1 is the first point, so its prediction is an extrapolation from the next four points; its amplification is 7.6.
This measures scatter in the published list. It does not say which of two values is right.
Selftest (planted truth): the same code on a smooth curve a (D - 3)^0.6 sampled at the list's D must return residuals below 1e-8 (its truncation error is 4e-9 at most), and a planted
+1e-4 on one point must come back as +1e-4 (interior, to 2%) and on D 3.1 as +1e-4 (extrapolation, to 2%). --mutate=linear swaps in linear
interpolation (the smooth control must fail); --mutate=nodetect drops the planted shift (the detection control must fail)."""
import sys
import numpy as np

args = [a for a in sys.argv[1:] if not a.startswith("--")]
mut = next((a[9:] for a in sys.argv[1:] if a.startswith("--mutate=")), None)


def lagr(xs, ys, x):
    if mut == "linear":
        xs, ys = xs[1:3], ys[1:3]                   # the two nearest points only
    w = np.ones(len(xs))
    for i in range(len(xs)):
        for j in range(len(xs)):
            if i != j:
                w[i] *= (x - xs[j]) / (xs[i] - xs[j])
    return float((w * ys).sum()), float(np.sqrt((w ** 2).sum()))


def analyse(D, G, span=0.006, dmax=3.2):
    inner = []
    for i in range(2, len(D) - 2):
        if D[i] > dmax:
            break
        if D[i + 2] - D[i - 2] > span:             # the list's spacing grows to 0.005 past D 3.134; there the cubic's own error is not small
            continue
        p, amp = lagr(D[[i - 2, i - 1, i + 1, i + 2]], G[[i - 2, i - 1, i + 1, i + 2]], D[i])
        inner.append((D[i], G[i] - p, amp))
    p, amp = lagr(D[1:5], G[1:5], D[0])
    return inner, (D[0], G[0] - p, amp)


def load(path):
    D, G = [], []
    for ln in open(path):
        t = ln.split()
        if len(t) == 2:
            D.append(float(t[0]))
            G.append(float(t[1]))
    return np.array(D), np.array(G)


bad = 0


def check(name, ok, detail):
    global bad
    print(("ok   " if ok else "FAIL ") + f"{name}: {detail}")
    bad += not ok


if "--selftest" in sys.argv:
    D, _ = load(args[0])
    G = 0.2 / 0.1 ** 0.6 * (D - 3.0) ** 0.6
    inner, first = analyse(D, G)
    worst = max(abs(r) for _, r, _ in inner + [first])
    check("selftest: smooth curve, all residuals", worst < 1e-8, f"largest |residual| {worst:.2e} over {len(inner) + 1} points (bar 1e-8)")
    G2 = G.copy()
    k = int(np.argmin(abs(D - 3.108)))
    G2[k] += 1e-4 if mut != "nodetect" else 0.0
    inner, first = analyse(D, G2)
    r = next(r for d, r, _ in inner if abs(d - D[k]) < 1e-12)
    check("selftest: planted +1e-4 at one interior point", abs(r - 1e-4) < 2e-6, f"D {D[k]:.4f}: residual {r:+.3e} (planted +1.000e-04)")
    G3 = G.copy()
    G3[0] += 1e-4 if mut != "nodetect" else 0.0
    inner, first = analyse(D, G3)
    check("selftest: planted +1e-4 at D 3.1", abs(first[1] - 1e-4) < 2e-6, f"residual {first[1]:+.3e} (planted +1.000e-04)")
    print(f"ecker_noise --selftest{(' --mutate=' + mut) if mut else ''}: {'FAIL' if bad else 'PASS'}")
    sys.exit(1 if bad else 0)

D, G = load(args[0])
inner, first = analyse(D, G)
print(f"{len(D)} points, D {D[0]} to {D[-1]}; cubic leave-one-out from two neighbours each side (interior), four points to the right (D 3.1)")
print("   D        published         residual    amplification  residual/amplification")
print(f"  {first[0]:.4f}  {G[0]:.13f}  {first[1]:+.3e}   {first[2]:5.2f}   {first[1] / first[2]:+.3e}   (extrapolation)")
for d, r, a in inner:
    print(f"  {d:.4f}  {G[int(np.argmin(abs(D - d)))]:.13f}  {r:+.3e}   {a:5.2f}   {r / a:+.3e}")
print("rms of residual/amplification by D range (interior points):")
for lo, hi in ((3.101, 3.110), (3.110, 3.120), (3.120, 3.134)):
    v = np.array([r / a for d, r, a in inner if lo < d <= hi])
    print(f"  D {lo:.3f} to {hi:.3f}: n {len(v):2d}  rms {np.sqrt((v ** 2).mean()):.2e}  max {abs(v).max():.2e}")
print(f"D 3.1 extrapolation: residual/amplification {first[1] / first[2]:+.2e}")
