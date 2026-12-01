"""Independent check of Lemmas B8.1-B8.2 (proof/C_selection.md section 11) with mpmath at 40 digits.

It evaluates Phi(z) = log z - log(1 - z^2)/2 with mpmath's principal log at points of the complex plane and shares
only that definition with lean/DSS/LemmaB8.lean (no polar form, no Q, no path parametrization by arc length).

1. B8.1: for 200 random kappa, delta and x in Sigma+, Re Phi and Re log are non-decreasing along P_x
   (ray arg = alpha, then the arc clockwise), sampled at 301 points, and P_x stays in Sigma+.
2. B8.2 anti-Stokes: along each circle |x| = r, r in (0.3, 20), the zeros of Re Phi for 0 <= arg x <= alpha are
   found by sign changes and bisection; there is exactly one for r > 1/sqrt2, at arccos(1/(2r^2))/2, and none
   for r < 1/sqrt2. Re Phi < 0 exactly where Re x^2 < 1/2 at 2000 random points.
3. B8.2 Stokes: chi = Phi - i pi/2. Im chi = -pi/2 on (0, 1); chi(x + i 1e-30) is w(x) > 0 to 1e-25 at x > 1;
   Im chi != 0 at 2000 random points of Sigma+ with Im x > 0.

--mutate=ray uses alpha = pi/6 (must fail), --mutate=curve uses arccos(1/r^2)/2 (must fail), --mutate=stokes
uses chi = Phi + i pi/2 (must fail). Exit 0 when every check passes, 1 otherwise.
"""
import argparse
import random
import sys

import mpmath as mp

mp.mp.dps = 40
ap = argparse.ArgumentParser()
ap.add_argument("--mutate", default="", choices=["", "ray", "curve", "stokes"])
a = ap.parse_args()
rng = random.Random(1135)
PI = mp.pi
fails = []


def Phi(z):
    return mp.log(z) - mp.log(1 - z * z) / 2


def alpha_of(kappa):
    return PI / 6 if a.mutate == "ray" else PI / 4 + kappa / 2


def in_sig(z, al, delta, R, tol=mp.mpf("1e-30")):
    r, ph = abs(z), mp.arg(z)
    return r > 0 and r <= R + tol and -tol <= ph <= al + tol and abs(z - 1) >= delta / 2 - tol


# 1. progressive paths
worst_drop, worst_bdrop, n_out = mp.mpf(0), mp.mpf(0), 0
R = mp.mpf(20)
for _ in range(200):
    kappa = mp.mpf(rng.uniform(0.01, 0.78))
    delta = mp.mpf(rng.uniform(0.01, 0.249))
    al = alpha_of(kappa)
    while True:
        r = mp.mpf(rng.uniform(0.02, 20))
        ph = mp.mpf(rng.uniform(0, float(PI / 4 + kappa / 2)))
        x = r * mp.expj(ph)
        if in_sig(x, PI / 4 + kappa / 2, delta, R):
            break
    pts = [r * j / 150 * mp.expj(al) for j in range(1, 151)]
    pts += [r * mp.expj(al - (al - ph) * j / 150) for j in range(1, 151)]
    vals = [mp.re(Phi(z)) for z in pts]
    bvals = [mp.re(mp.log(z)) for z in pts]
    for u, v in zip(vals, vals[1:]):
        worst_drop = max(worst_drop, u - v)
    for u, v in zip(bvals, bvals[1:]):
        worst_bdrop = max(worst_bdrop, u - v)
    n_out += sum(not in_sig(z, PI / 4 + kappa / 2, delta, R) for z in pts)
print("B8.1: largest drop of Re Phi along P_x %s, of Re log %s, points outside Sigma+ %d"
      % (mp.nstr(worst_drop, 3), mp.nstr(worst_bdrop, 3), n_out))
if worst_drop > mp.mpf("1e-30") or worst_bdrop > mp.mpf("1e-30") or n_out:
    fails.append("B8.1")


# 2. anti-Stokes curve
def curve(r):
    return mp.acos(1 / r**2) / 2 if a.mutate == "curve" else mp.acos(1 / (2 * r**2)) / 2


al = PI / 4 + mp.mpf("0.3") / 2
worst_c, bad_count = mp.mpf(0), 0
for k in range(400):
    r = mp.mpf("0.3") + mp.mpf(k) / 400 * mp.mpf("19.7")
    if abs(r - 1) < mp.mpf("0.01"):
        continue
    f = lambda t: mp.re(Phi(r * mp.expj(t)))
    grid = [al * j / 400 for j in range(401)]
    zeros = []
    for t0, t1 in zip(grid, grid[1:]):
        if f(t0) == 0:
            zeros.append(t0)
        elif f(t0) * f(t1) < 0:
            zeros.append(mp.findroot(f, (t0, t1), solver="bisect"))
    expect = 1 if r > 1 / mp.sqrt(2) else 0
    if len(zeros) != expect:
        bad_count += 1
        continue
    if expect:
        worst_c = max(worst_c, abs(zeros[0] - curve(r)))
neg_bad = 0
for _ in range(2000):
    z = mp.mpc(rng.uniform(0.01, 5), rng.uniform(0.01, 5))
    if abs(z - 1) < 0.05:
        continue
    if (mp.re(Phi(z)) < 0) != (mp.re(z * z) < mp.mpf(1) / 2):
        neg_bad += 1
print("B8.2 anti-Stokes: circles with the wrong number of zeros %d, largest |zero - curve(r)| %s, "
      "sign mismatches of Re Phi < 0 vs Re x^2 < 1/2: %d" % (bad_count, mp.nstr(worst_c, 3), neg_bad))
if bad_count or worst_c > mp.mpf("1e-25") or neg_bad:
    fails.append("anti-Stokes")


# 3. Stokes line
def chi(z):
    return Phi(z) + (1 if a.mutate == "stokes" else -1) * PI / 2 * 1j


seg_bad = sum(abs(mp.im(chi(mp.mpf(X) / 100)) + PI / 2) > mp.mpf("1e-30") for X in range(1, 100))
edge_err, edge_min = mp.mpf(0), mp.inf
for k in range(1, 200):
    X = 1 + mp.mpf(k) / 10
    w = -mp.log(1 - 1 / X**2) / 2
    edge_err = max(edge_err, abs(chi(mp.mpc(X, mp.mpf("1e-30"))) - w))
    edge_min = min(edge_min, w)
im_min = mp.inf
for _ in range(2000):
    kappa = mp.mpf(rng.uniform(0.01, 0.78))
    z = mp.mpf(rng.uniform(0.02, 20)) * mp.expj(mp.mpf(rng.uniform(1e-6, float(PI / 4 + kappa / 2))))
    if abs(z - 1) < 0.01:
        continue
    im_min = min(im_min, abs(mp.im(chi(z))) / mp.im(z) * abs(z) ** 3)
print("B8.2 Stokes: points of (0, 1) with Im chi != -pi/2: %d; largest |chi(x + i0) - w(x)| %s; smallest w %s; "
      "smallest |Im chi| |x|^3 / Im x on Sigma+ %s" % (seg_bad, mp.nstr(edge_err, 3), mp.nstr(edge_min, 3),
                                                      mp.nstr(im_min, 3)))
if seg_bad or edge_err > mp.mpf("1e-25") or not edge_min > 0 or not im_min > 0:
    fails.append("Stokes")

print("FAIL: " + ", ".join(fails) if fails else "all checks pass")
sys.exit(1 if fails else 0)
