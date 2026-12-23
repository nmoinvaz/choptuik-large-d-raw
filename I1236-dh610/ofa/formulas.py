"""The three Delta(D) formulas continued to complex D (mpmath, 50 digits):
  f57   hp/data/delta_formula.json: Chebyshev series in zeta, cut [-8, 3] (n_s = -10)
  ref57 hp/data/formula_cut_refit_ns-18.2_K56_allrows.json: the README's Chebyshev series, cut [-16.2, 3]
  rat   solver/data/formula_coefficients.json: the README's rational function of 1/(D - 2), fitted on 4 <= D <= 30.2
The branch of the square root is sqrt(u - 1) sqrt(u + 1) (principal values), analytic off the cut and equal to the real
positive root for u > 1, so that |zeta| < 1."""
import json
import os
import mpmath as mp

R = "/home/nathan/Source/choptuik-1236"
mp.mp.dps = 50


def _load(p):
    return json.load(open(os.path.join(R, p)))


F57 = _load("hp/data/delta_formula.json")
REF = _load("hp/data/formula_cut_refit_ns-18.2_K56_allrows.json")
RAT = _load("solver/data/formula_coefficients.json")


def cheb(D, F):
    D = mp.mpmathify(D)
    ns = mp.mpf(F.get("n_s_exact", F["n_s"]))
    u = (2 * (D - 2) - (1 + ns)) / (1 - ns)
    zeta = u - mp.sqrt(u - 1) * mp.sqrt(u + 1)
    x = 2 * zeta - 1
    b1 = b2 = mp.mpf(0)
    for c in reversed(F["c"][1:]):
        b1, b2 = 2 * x * b1 - b2 + mp.mpf(c), b1
    return mp.mpf(F["c"][0]) + x * b1 - b2


def f57(D):
    return cheb(D, F57)


def ref57(D):
    return cheb(D, REF)


def rat(D):
    e = 1 / (mp.mpmathify(D) - 2)
    a = [mp.mpf(v) for v in RAT["a"]]
    b = [mp.mpf(v) for v in RAT["b"]]
    num = sum(c * e**k for k, c in enumerate(a))
    den = 1 + sum(c * e ** (k + 1) for k, c in enumerate(b))
    return num / den
