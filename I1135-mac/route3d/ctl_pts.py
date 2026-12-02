"""Control points for the six families: (1) the float sup location; (2) the first failing row of the (n-4)-grid in
the Lean evaluator (exact fractions); (3) a lattice point (nu, j) and S' < S where Fam.bad holds on the point box."""
import json
from fractions import Fraction as Fr
import numpy as np
D = json.load(open('gen_fam.json'))
S = {'m2': Fr(56383, 100000), 'm0': Fr(92291, 100000), 'z1': Fr(10454, 10000), 'z0': Fr(95300, 100000),
     'p2': Fr(11776, 10000), 'p1': Fr(26324, 10000)}
NG = {'m2': 28, 'm0': 12, 'z1': 32, 'z0': 20, 'p2': 16, 'p1': 60}
W0, W1 = Fr(38221, 10000), Fr(38222, 10000)
W = 2 * np.pi / 1.64389375
ev = lambda M, s, u, w: sum(c * s ** A * u ** B * w ** E for c, A, B, E in M)
def loM(m, B): return B[0] ** m[1] * B[2] ** m[2] * B[4] ** m[3]
def hiM(m, B): return B[1] ** m[1] * B[3] ** m[2] * B[5] ** m[3]
def hiB(B, P): return sum(m[0] * (hiM(m, B) if m[0] >= 0 else loM(m, B)) for m in P)
def loB(B, P): return sum(m[0] * (loM(m, B) if m[0] >= 0 else hiM(m, B)) for m in P)
def sqB(lo, hi): return max(lo * lo, hi * hi)
def sqLo(lo, hi): return 0 if lo <= 0 <= hi else min(lo * lo, hi * hi)
def prod(xs):
    r = 1
    for x in xs: r *= x
    return r
def ok(f, K, B):
    lps = [loB(B, Fm) for Fm in f['Fs']]
    return K >= 0 and all(x > 0 for x in lps) and sqB(loB(B, f['nR']), hiB(B, f['nR'])) + sqB(loB(B, f['nI']), hiB(B, f['nI'])) <= K * prod(lps)
def bad(f, K, B):
    lps = [loB(B, Fm) for Fm in f['Fs']]
    hps = [hiB(B, Fm) for Fm in f['Fs']]
    return K >= 0 and all(x > 0 for x in lps) and K * prod(hps) < sqLo(loB(B, f['nR']), hiB(B, f['nR'])) + sqLo(loB(B, f['nI']), hiB(B, f['nI']))
def r(f, s, u):
    c0 = f['K0'] ** 2 / 1024
    return np.sqrt((ev(f['nR'], s, u, W) ** 2 + ev(f['nI'], s, u, W) ** 2) / (c0 * prod([ev(Fm, s, u, W) for Fm in f['Fs']])))
for name in ['m2', 'm0', 'z1', 'z0', 'p2', 'p1']:
    f = D[name]
    c0 = Fr(f['K0'] ** 2, 1024)
    sg, ug = np.meshgrid(np.linspace(0, 1/3, 601), np.linspace(0, .5, 901), indexing='ij')
    rr = r(f, sg, ug)
    kk = np.unravel_index(np.argmax(rr), rr.shape)
    n = NG[name] - 4
    first = None
    for a in range(n + 1):
        for c in range(n + 1):
            B = (Fr(a, 3 * n), Fr(a + 1, 3 * n), Fr(c, 2 * n), Fr(c + 1, 2 * n), W0, W1)
            if not ok(f, c0 * S[name] ** 2, B):
                first = (a, c)
                break
        if first: break
    # lattice candidates near the sup: nu = round(1/s) >= 3, j with u = nu/j
    s0, u0 = sg[kk], ug[kk]
    cands = []
    for nu in sorted({3, 4, 5, 10, 100, 1000, max(3, int(round(1 / s0))) if s0 > 0 else 1000}):
        for j in sorted({2 * nu, 10 ** 4, 10 ** 6, max(2 * nu, int(round(nu / u0))) if u0 > 0 else 10 ** 6}):
            if j < 2 * nu: continue
            cands.append((float(r(f, 1 / nu, nu / j)), nu, j))
    cands.sort(reverse=True)
    v, nu, j = cands[0]
    # S' = v rounded down to 2 significant digits after the point; check bad on the point box
    Sp = Fr(int(v * 100), 100)
    B = (Fr(1, nu), Fr(1, nu), Fr(nu, j), Fr(nu, j), W0, W1)
    print(name, 'sup %.7f at s %.4f u %.4f' % (rr[kk], s0, u0), 'S', float(S[name]),
          '| n-4=%d first failing (a, c) =' % n, first,
          '| best lattice nu %d j %d value %.6f S\' %s bad %s, bad at S %s' % (nu, j, v, Sp, bad(f, c0 * Sp ** 2, B), bad(f, c0 * S[name] ** 2, B)),
          flush=True)
