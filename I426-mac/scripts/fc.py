# forecast of the inside count: scale each double-run B radius (and X radius) by a factor, keep its midpoint
import json, sys
from fractions import Fraction
sys.path.insert(0, '.')
import stored as S
import compare as C
boxes, jac, _, _ = C.read_log(sys.argv[1])
d = json.load(open(sys.argv[2]))
pil_a, pil_b = sys.argv[3], sys.argv[4]
def rd(fn, tag='p1'):
    jj = {}
    for ln in open(fn):
        p = ln.split()
        if p and p[0] in ('JAC', 'JACD') and p[1] == tag:
            f = (lambda s: Fraction(float.fromhex(s))) if p[0] == 'JAC' else Fraction
            jj[(int(p[2]), int(p[3]))] = (f(p[4]), f(p[5]))
    return jj
pa, pb = rd(pil_a), rd(pil_b)
fac = {k: float(S.rad(pb[k]) / S.rad(pa[k])) for k in pa if k[0] < 38 and k[1] < 38}
b, J = boxes['xia'], jac['xia']
def inside(mine, ref, f):
    m, r = S.mid(mine), S.rad(mine) * Fraction(f)
    return ref[0] <= m - r and m + r <= ref[1]
for mode in ('per-entry', 'uniform-median', 'uniform-max'):
    import statistics
    vals = sorted(fac.values())
    u = {'uniform-median': statistics.median(vals), 'uniform-max': vals[-1]}.get(mode)
    n = 0
    for k in range(19):   # X: the state radius did not change in the pilot (factor 1)
        X = (S.midrad(d['X'][k][0]), S.midrad(d['X'][k][1]))
        n += inside(b[2*k], X[0], 1) + inside(b[2*k+1], X[1], 1)
    neg = lambda a: (-a[1], -a[0])
    for i in range(19):
        for j in range(19):
            re, im = S.midrad(d['B'][i][j][0]), S.midrad(d['B'][i][j][1])
            for (key, sgn, ref) in (((2*i, 2*j), 1, re), ((2*i+1, 2*j+1), 1, re), ((2*i+1, 2*j), 1, im), ((2*i, 2*j+1), -1, im)):
                f = fac[key] if u is None else u
                mine = J[key] if sgn == 1 else neg(J[key])
                n += inside(mine, ref, f)
    print(mode, f"{u if u else '':}", 'forecast inside', n, 'of 1482')
