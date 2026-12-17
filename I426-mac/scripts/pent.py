import sys, statistics
from fractions import Fraction
sys.path.insert(0, '.')
import stored as S
def rd(fn, tag):
    jac = {}
    for ln in open(fn):
        p = ln.split()
        if p and p[0] in ('JAC', 'JACD') and p[1] == tag:
            f = (lambda s: Fraction(float.fromhex(s))) if p[0] == 'JAC' else Fraction
            jac[(int(p[2]), int(p[3]))] = (f(p[4]), f(p[5]))
    return jac
tag = sys.argv[3] if len(sys.argv) > 3 else 'p1'
a, b = rd(sys.argv[1], tag), rd(sys.argv[2], tag)
r = {k: float(S.rad(b[k]) / S.rad(a[k])) for k in a if k[0] < 38 and k[1] < 38}
v = sorted(r.values())
print('all: b/a radius ratio min/median/max', f"{v[0]:.3f} {statistics.median(v):.3f} {v[-1]:.3f}")
rows, cols = {0, 5, 6, 11}, {2, 3, 8, 9, 15}
w = sorted(r[k] for k in r if k[0] // 2 in rows and k[1] // 2 in cols)
print('worst block (rows 0,5,6,11; cols 2,3,8,9,15): min/median/max', f"{w[0]:.3f} {statistics.median(w):.3f} {w[-1]:.3f}")
