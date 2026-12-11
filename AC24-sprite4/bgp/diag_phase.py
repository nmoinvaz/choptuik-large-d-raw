import sys, json, math
import numpy as np
import mpmath as mp
sys.path.insert(0, '/home/sprite/wac24/solver/proof')
import la
mp.mp.dps = 60
d = json.load(open(sys.argv[1]))
from fractions import Fraction
fr = Fraction(d["gamma"]); alpha = mp.acosh(1/mp.sqrt(1+9*mp.mpf(fr.numerator)/fr.denominator))
n = np.array([r["n"] for r in d["roots"]], float)
eps = [mp.mpf(r["B"]["eps"]) for r in d["roots"]]
for nmin in (4, 8, 12):
    m = n >= nmin
    e = np.array([float(x) for x in eps])[m]; nn = n[m]
    for pw in ([1], [1, 3], [1, 3, 5], [1, 3, 5, 7]):
        # n pi = alpha/eps + sum b_j eps^j   (free alpha)
        X = np.column_stack([1/e] + [e**p for p in pw]); y = nn*math.pi
        s = np.abs(X).max(0)
        r = la.lstsq(X/s, y, cov=False)
        c = r.x/s
        print(f"nmin {nmin} powers {pw}: alpha_fit = {c[0]:.12f} (exact {float(alpha):.12f}, diff {c[0]-float(alpha):+.1e}), b = {['%.5f' % x for x in c[1:]]}, resid max {np.max(np.abs(r.resid)):.1e}, cond {r.cond:.1e}")
    # alpha fixed: phase function (n pi - alpha/eps)/eps = b1 + b3 eps^2 + ...
    ph = np.array([float((int(k)*mp.pi - alpha/x)/x) for k, x in zip(nn, np.array(eps)[m])])
    for pw in ([0], [0, 2], [0, 2, 4], [0, 2, 4, 6]):
        X = np.column_stack([e**p for p in pw])
        s = np.abs(X).max(0); r = la.lstsq(X/s, ph, cov=False); c = r.x/s
        print(f"   alpha fixed, (n pi - alpha/eps)/eps = sum b eps^{pw}: b = {['%.6f' % x for x in c]}, resid max {np.max(np.abs(r.resid)):.1e}")
