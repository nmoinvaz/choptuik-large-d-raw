import os, sys
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1236/hp"))
import numpy as np
import complexd_check as cc
import complexd as cd
W = os.path.expanduser("~/Source/i1236-dh370-work/s7")
s, zh, zl = cc.fixture(32, W)
ch, cl = cd.lift(s, zh, zl)
N, M = 5, 32
s.factor_c(ch, cl, 0.0, 0.0)
Rh, Rl, _ = cd.coefficients_c(s, ch, cl, (0.0, 0.0), N, 0)
Ih, Il, _ = cd.coefficients_c(s, ch, cl, (0.0, 0.0), N, 1)
for k in range(1, N + 1):
    rh, rl = cd.rotate(Rh[k], Rl[k], s, M, k)
    print(f"eta 0, k {k}: im-direction against i^k x re-direction {cc.rel(Ih[k], Il[k], rh, rl):.3e}", flush=True)
