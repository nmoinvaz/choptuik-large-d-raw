import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import numpy as np
import complexd as cd
import complexd_check as cc
s, zh, zl = cc.fixture(32, "/home/nathan/Source/out-1236")
zh, zl = np.asarray(zh), np.asarray(zl)
N = 6
Rh, Rl = cc.real_coefficients(s, zh, zl, N)
ch, cl = cd.lift(s, zh, zl)
s.factor_c(ch, cl, 0.0, 0.0)
Ch, Cl, _ = cd.coefficients_c(s, ch, cl, (0.0, 0.0), N, 0)
for k in range(1, N + 1):
    lh, ll = cd.lift(s, Rh[k], Rl[k])
    ch_, cl_ = np.asarray(Ch[k]), np.asarray(Cl[k]); lh = np.asarray(lh); ll = np.asarray(ll)
    nd = int(((ch_ != lh) | (cl_ != ll)).sum())
    print(f"order {k}: rel {cc.rel(Ch[k], Cl[k], lh, ll):.3e}, entries differing {nd} of {len(lh)}", flush=True)
