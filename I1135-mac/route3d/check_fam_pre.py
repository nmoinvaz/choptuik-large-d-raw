"""Pre-Lean checks of gen_fam.json: (1) 32 (nR + i nI)/(K0 prod g) equals route3_bound's n/dd (fams.pkl) at random
points; (2) the float sup of sqrt((nR^2 + nI^2)/(c0 prod F)), c0 = K0^2/1024; (3) the Lean evaluator (Fam.ok) in exact
fractions on the n-grid, w in [3.8221, 3.8222]."""
import json, pickle, random, sys
from fractions import Fraction as Fr
import numpy as np
import sympy as sp
D = json.load(open('gen_fam.json'))
F = pickle.load(open('fams.pkl', 'rb'))
s, u, w = sp.symbols('s u w', positive=True)
loc = {'s': s, 'u': u, 'w': w, 'I': sp.I}
KEY = {'m2': ('m', 'nu - 2'), 'm0': ('m', '1'), 'z1': ('0', '-1'), 'z0': ('0', '1'), 'p2': ('p', 'nu + 2'),
       'p1': ('p', '-1')}
S = {'m2': Fr(56383, 100000), 'm0': Fr(92291, 100000), 'z1': Fr(10454, 10000), 'z0': Fr(95300, 100000),
     'p2': Fr(11776, 10000), 'p1': Fr(26324, 10000)}
NG = {'m2': 28, 'm0': 12, 'z1': 32, 'z0': 20, 'p2': 16, 'p1': 60}
W0, W1 = Fr(38221, 10000), Fr(38222, 10000)
ev = lambda M, S_, U_, Wv: sum(c * S_ ** A * U_ ** B * Wv ** E for c, A, B, E in M)
def loM(m, B): return B[0] ** m[1] * B[2] ** m[2] * B[4] ** m[3]
def hiM(m, B): return B[1] ** m[1] * B[3] ** m[2] * B[5] ** m[3]
def hiB(B, P): return sum(m[0] * (hiM(m, B) if m[0] >= 0 else loM(m, B)) for m in P)
def loB(B, P): return sum(m[0] * (loM(m, B) if m[0] >= 0 else hiM(m, B)) for m in P)
def ok(f, B):
    lps = [loB(B, Fm) for Fm in f['Fs']]
    if f['K'] < 0 or any(x < 0 for x in lps): return False
    lp = 1
    for x in lps: lp *= x
    sq = lambda lo, hi: max(lo * lo, hi * hi)
    return sq(loB(B, f['nR']), hiB(B, f['nR'])) + sq(loB(B, f['nI']), hiB(B, f['nI'])) <= f['K'] * lp
only = sys.argv[1:] or list(D)
W = float(2 * sp.pi / sp.Rational('1.64389375'))
for name in only:
    f = D[name]
    lr = sp.sympify(f['lr'], locals={'nu': sp.Symbol('nu')})
    n_rb = sp.lambdify((s, u, w), sp.sympify(F[KEY[name]][0], locals=loc), 'numpy')
    d_rb = sp.lambdify((s, u, w), sp.sympify(F[KEY[name]][1], locals=loc), 'numpy')
    Xs = [(1, 'nu'), (2, 'nu'), (-1, 'lr'), (0, 'lr'), (-2, 'lr')]
    def mine(S_, U_, Wv):
        g = 1
        for kk, X in Xs:
            Xj = U_ if X == 'nu' else float(sp.expand(lr.subs('nu', 1 / sp.Symbol('s')) * sp.Symbol('s')).subs('s', S_)) * U_
            g *= 2 + kk * S_ * U_ + 1j * Xj * Wv
        return 32 * (ev(f['nR'], S_, U_, Wv) + 1j * ev(f['nI'], S_, U_, Wv)) / (f['K0'] * g)
    rel = 0
    for _ in range(50):
        S_, U_, Wv = random.uniform(0, 1/3), random.uniform(0, .5), random.uniform(1, 5)
        x, y = mine(S_, U_, Wv), n_rb(S_, U_, Wv) / d_rb(S_, U_, Wv)
        rel = max(rel, abs(x - y) / abs(y))
    c0 = Fr(f['K0'] ** 2, 1024)
    sg, ug = np.meshgrid(np.linspace(0, 1/3, 601), np.linspace(0, .5, 901), indexing='ij')
    num = ev(f['nR'], sg, ug, W) ** 2 + ev(f['nI'], sg, ug, W) ** 2
    den = float(c0) * np.prod([ev(Fm, sg, ug, W) for Fm in f['Fs']], axis=0)
    r = np.sqrt(num / den)
    kk = np.unravel_index(np.argmax(r), r.shape)
    fam = dict(nR=f['nR'], nI=f['nI'], Fs=f['Fs'], K=c0 * S[name] ** 2)
    n = NG[name]
    def cover(n):
        bad = 0
        for A in range(n + 1):
            for C in range(n + 1):
                B = (Fr(A, 3 * n), Fr(A + 1, 3 * n), Fr(C, 2 * n), Fr(C + 1, 2 * n), W0, W1)
                bad += not ok(fam, B)
        return bad
    print(name, 'vs route3_bound rel %.2e' % rel, 'sup %.7f at s %.4f u %.4f' % (r[kk], sg[kk], ug[kk]),
          'S', float(S[name]), 'c0', c0, 'cover n=%d bad %d' % (n, cover(n)), 'n=%d bad %d' % (n - 4, cover(n - 4)),
          flush=True)
