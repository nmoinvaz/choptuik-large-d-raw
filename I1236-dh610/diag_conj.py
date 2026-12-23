import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import numpy as np
import complexd as cd, complexd_check as cc
from s9_check import dd_max
s, zh, zl = cc.fixture(32, "/home/nathan/Source/out-1236")
zh, zl = np.asarray(zh), np.asarray(zl)
ch, cl = cd.lift(s, zh, zl)
e0 = 0.0
for e1 in (0.03, 0.0625):
    cd.factor_dd(s, ch, cl, (e0, 0.0))
    Zh, Zl, norms = cd.coefficients_c(s, ch, cl, (e0, 0.0), 8, 1)
    ph, pl = cd.predict(Zh, Zl, e1 - e0)
    ch, cl, hist = cd.newton_dd_c(s, ph, pl, (e1, 0.0))
    e0 = e1
np.savez("nd_m32_state.npz", zh=ch, zl=cl)
fh, fl = s.residual_c(ch, cl, e0, 0.0); print("F at z, +eta", dd_max(fh, fl))
kh, kl = cd.conj(s, ch, cl, 32)
fh, fl = s.residual_c(kh, kl, -e0, 0.0); print("F at conj z, -eta", dd_max(fh, fl))
fh, fl = s.residual_c(kh, kl, e0, 0.0); print("F at conj z, +eta (control, must be large)", dd_max(fh, fl))
