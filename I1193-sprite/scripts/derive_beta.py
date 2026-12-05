"""E2's symbolic check of #1193's hand derivation (sympy), with controls that must fail, and the same identity on stored nodes.

With eps = n - 1 and B = eps beta (X = B - 1):
  slaving   (w d_th - eps - q) X = q          becomes   (w d_th - q - eps) beta = -1   (divide by eps)
  c eq.     2 z c_z = G = eps c (a^2 - 1)     becomes   2 z c_z = c (1/beta - eps)       (a^2 = 1/B = 1/(eps beta))
usage: derive_beta.py [--mutate=1..5] [STATE.npz]     exit 1 when a check fails (each --mutate must make it fail)
"""
import sys

import numpy as np
import sympy as sp

opts = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
mut = int(opts.get("mutate", 0))
paths = [a for a in sys.argv[1:] if not a.startswith("--")]

th, w, eps = sp.symbols("theta omega epsilon", positive=True)
q = sp.Function("q")(th)
beta = sp.Function("beta")(th)
c = sp.Function("c")(th)
ok = True


def report(name, good):
    global ok
    ok = ok and good
    print("%-78s %s" % (name, "PASS" if good else "FAIL"))


# --- 1. the slaving equation. original residual R0 = (w d - eps - q) X - q with X = eps beta - 1
X = eps * beta - 1
R0 = w * sp.diff(X, th) - eps * X - q * X - q
# the claim: R0 = eps * [(w d - q - eps) beta + 1]; mutations change the claim (a sign, the +1, a missing eps, B = eps^2 beta)
claim = {0: (w * sp.diff(beta, th) - q * beta - eps * beta + 1),
         1: (w * sp.diff(beta, th) - q * beta + eps * beta + 1),     # sign of the eps term
         2: (w * sp.diff(beta, th) - q * beta - eps * beta - 1),     # sign of the source
         3: (w * sp.diff(beta, th) - q * beta + 1),                  # eps term dropped
         4: (w * sp.diff(beta, th) - q * beta - eps * beta + 1),     # B = eps^2 beta below (changes R0)
         5: (w * sp.diff(beta, th) - q * beta - eps * beta + 1)}[mut]
if mut == 4:
    X4 = eps ** 2 * beta - 1
    R0 = w * sp.diff(X4, th) - eps * X4 - q * X4 - q
d1 = sp.simplify(sp.expand(R0 - eps * claim))
print("slaving: R0 - eps*claim =", d1)
report("1. (w d - eps - q) X - q = eps [(w d - q - eps) beta + 1] identically", d1 == 0)
lim = sp.simplify(claim.subs(eps, 0))
print("   at eps = 0 the claim reads:", sp.Eq(lim, 0))

# --- 2. the c equation: G = eps c (a^2 - 1) with a^2 = 1/B = 1/(eps beta)
a2 = 1 / (eps * beta)
G = eps * c * (a2 - 1)
cl = {0: c * (1 / beta - eps), 1: c * (1 / beta + eps), 2: c / beta, 3: c * (1 / beta - eps), 4: c * (1 / beta - eps), 5: c * (1 / beta - eps)}[mut]
if mut == 5:
    G = eps * c * (a2 + 1)  # the metric function written with the wrong sign of the 1
d2 = sp.simplify(G - cl)
print("c equation: G - c (1/beta - eps) =", d2)
report("2. G = eps c (a^2 - 1) = c (1/beta - eps) identically", d2 == 0)

# --- 3. the same identity on stored nodes (float64): R0 evaluated with hp's a, against eps * the rescaled residual
if paths:
    sys.path.insert(0, "/home/sprite/out1193/scripts")
    sys.path.insert(0, "/home/sprite/w1193/solver/factored")
    import e1lib as L
    from fseries_s import FactoredS, dmat_even
    S = L.load(paths[0])
    D, M = S["D"], S["M"]
    e = D - 3.0
    om = 2 * np.pi / S["Delta"]
    De = dmat_even(M)
    worst0 = worst1 = worst2 = rowsum = rnd = 0.0
    for nd in S["nodes"]:
        x = nd["x"]
        qs = ((x - nd["c"]) * nd["p"] ** 2 + (x + nd["c"]) * nd["m"] ** 2) / x
        B = 1 / nd["a"] ** 2
        bt = B / e
        Xn = B - 1
        r0 = om * (De @ Xn) - e * Xn - qs * Xn - qs
        rb = om * (De @ bt) - qs * bt - (e if mut != 1 else -e) * bt + 1.0
        scale = np.max(np.abs(qs)) + np.max(np.abs(om * (De @ Xn))) + 1.0  # size of the terms of R0
        worst0 = max(worst0, np.max(np.abs(r0)) / scale)
        pred = -om * (De @ np.ones(M))  # R0 - eps R_beta = -w D(1): the matrix's own constant-annihilation error, exactly
        worst1 = max(worst1, np.max(np.abs((r0 - e * rb) - pred)) / scale)
        rowsum = max(rowsum, np.max(np.abs(pred)) / scale)
        # rounding scale of the two matrix-vector products (entries of D reach M/pi): u omega |D||B|, both terms, in units of `scale`
        rnd = max(rnd, 2 * 1.1e-16 * om * np.max(np.abs(De) @ np.abs(B)) / scale)
        G = e * nd["c"] * (nd["a"] ** 2 - 1)
        Gb = nd["c"] * (1 / bt - e)
        worst2 = max(worst2, np.max(np.abs(G - Gb)) / np.max(np.abs(G)))
    print("   nodes of %s: max |R0| / terms = %.2e (hp's tau truncation); |R0 - eps R_beta + w D(1)| / terms = %.2e (w D(1) alone: %.1e; rounding scale of the products %.1e); |G - c(1/beta - eps)|/|G| = %.2e" % (
        paths[0].split("/")[-1], worst0, worst1, rowsum, rnd, worst2))
    report("3. numeric: R0 = eps R_beta - w D(1) to 100x the rounding scale of the products, and G = c (1/beta - eps) to 1e-13, on the nodes", worst1 < 100 * rnd and worst2 < 1e-13)
print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
