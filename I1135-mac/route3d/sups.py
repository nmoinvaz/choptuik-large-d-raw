"""For each family of route3_bound.families: the sup of |n/dd| over s in [0,1/3], u in [0,1/2] (fine float grid and
local refinement), and the smallest uniform n-grid on which the corner-bound evaluator (Route3Sup's Fam.ok, in
floats) passes with route3_bound's S."""
import pickle, sys
import numpy as np
import sympy as sp
from scipy.optimize import minimize
s, u, w = sp.symbols('s u w', positive=True)
I = sp.I
W = float(2 * sp.pi / sp.Rational('1.64389375'))
F = pickle.load(open('fams.pkl', 'rb'))
S = {('m', 'nu - 2'): 0.56383, ('m', '1'): 0.92291, ('0', 'nu'): 1.1028, ('0', '-1'): 1.0454, ('0', '1'): 0.95300,
     ('p', 'nu + 2'): 1.1776, ('p', '-1'): 2.6324}
loc = {'s': s, 'u': u, 'w': w, 'I': I}
def polys(key):
    n = sp.sympify(F[key][0], locals=loc)
    dd = sp.sympify(F[key][1], locals=loc)
    n = sp.expand(n)
    nR = sp.expand((n + sp.conjugate(n)) / 2)
    nI = sp.expand((n - sp.conjugate(n)) / (2 * I))
    fac = sp.factor_list(dd)
    c0 = fac[0]
    Fs = []
    for f, m in fac[1]:
        f2 = sp.expand(f * sp.conjugate(f))
        Fs += [f2] * m
    return nR, nI, c0, Fs
def mono(P):
    P = sp.Poly(sp.expand(P), s, u, w)
    return [(float(c), a, b, e) for (a, b, e), c in P.terms()]
def evm(M, S_, U_, Wv):
    return sum(c * S_ ** a * U_ ** b * Wv ** e for c, a, b, e in M)
def bounds(M, s0, s1, u0, u1, w0, w1):
    lo = np.zeros_like(s0); hi = np.zeros_like(s0)
    for c, a, b, e in M:
        vl = s0 ** a * u0 ** b * w0 ** e; vh = s1 ** a * u1 ** b * w1 ** e
        if c >= 0: lo += c * vl; hi += c * vh
        else: lo += c * vh; hi += c * vl
    return lo, hi
w0, w1 = 3.8221, 3.8222
for key in F:
    nR, nI, c0, Fs = polys(key)
    assert all(sp.im(sp.expand(x)) == 0 for x in (nR, nI)), key
    mR, mI, mF = mono(nR), mono(nI), [mono(f) for f in Fs]
    K = (S[key] * abs(complex(c0))) ** 2
    def ratio(S_, U_):
        num = evm(mR, S_, U_, W) ** 2 + evm(mI, S_, U_, W) ** 2
        den = np.prod([evm(f, S_, U_, W) for f in mF], axis=0) * abs(complex(c0)) ** 2
        return np.sqrt(num / den)
    sg, ug = np.meshgrid(np.linspace(0, 1/3, 1201), np.linspace(0, 0.5, 1801), indexing='ij')
    r = ratio(sg, ug)
    k = np.unravel_index(np.argmax(r), r.shape)
    best = (r[k], sg[k], ug[k])
    res = minimize(lambda x: -ratio(np.clip(x[0], 0, 1/3), np.clip(x[1], 0, .5)), [sg[k], ug[k]], method='Nelder-Mead',
                   options={'xatol': 1e-12, 'fatol': 1e-15})
    sup = max(best[0], -res.fun)
    xs = np.clip(res.x, [0, 0], [1/3, .5])
    # smallest uniform grid passing
    passn = None
    for n in list(range(8, 200, 4)) + [240, 300, 400, 500, 600, 800]:
        a = np.arange(n + 1)
        A_, C_ = np.meshgrid(a, a, indexing='ij')
        s0, s1, u0, u1 = A_ / (3 * n), (A_ + 1) / (3 * n), C_ / (2 * n), (C_ + 1) / (2 * n)
        loR, hiR = bounds(mR, s0, s1, u0, u1, w0, w1); loI, hiI = bounds(mI, s0, s1, u0, u1, w0, w1)
        lhs = np.maximum(loR ** 2, hiR ** 2) + np.maximum(loI ** 2, hiI ** 2)
        lp = np.ones_like(s0); okpos = np.ones_like(s0, dtype=bool)
        for f in mF:
            l, _ = bounds(f, s0, s1, u0, u1, w0, w1); okpos &= l >= 0; lp *= l
        ok = okpos & (lhs <= K * lp * (1 - 1e-12))
        if ok.all():
            passn = n; break
        nfail = (~ok).sum()
    print(key, 'S', S[key], 'sup %.7f at s %.5f u %.5f' % (sup, xs[0], xs[1]), 'margin %.4f' % (S[key] / sup - 1),
          'grid pass n', passn, '(%d boxes)' % ((passn + 1) ** 2 if passn else -1), 'terms', len(mR), len(mI),
          'c0', c0, flush=True)
