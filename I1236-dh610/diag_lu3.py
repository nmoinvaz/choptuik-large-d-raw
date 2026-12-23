import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import numpy as np
import complexd as cd
import complexd_check as cc
s, zh, zl = cc.fixture(32, "/home/nathan/Source/out-1236")
zh, zl = np.asarray(zh), np.asarray(zl)
n = len(zh)
r = s.newton(zh, zl)
print("real pivots", r[4], r[5])
rng = np.random.default_rng(1)
bh = rng.standard_normal(n); bl = bh * 1e-17 * rng.standard_normal(n)
xr = [np.asarray(v) for v in s.lu_solve(bh, bl)]
ch, cl = cd.lift(s, zh, zl)
pr = s.factor_c(ch, cl, 0.0, 0.0, 0)
print("complex pivots", pr)
bch, bcl = cd.lift(s, bh, bl)
xc = [np.asarray(v) for v in s.lu_solve(bch, bcl)]
xch, xcl = cd.lift(s, xr[0], xr[1])
print("rhs lift, solve: hi differ", int((xc[0] != xch).sum()), "lo differ", int((xc[1] != xcl).sum()),
      "max rel", float(np.max(np.abs((xc[0]-xch)+(xc[1]-xcl))/np.maximum(np.abs(xch),1e-300))))
