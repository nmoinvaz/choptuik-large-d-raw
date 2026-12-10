import os, sys, time
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1236/hp"))
import numpy as np
import complexd_check as cc
import complexd as cd
s, zh, zl = cc.fixture(32, os.path.expanduser("~/Source/i1236-dh370-work/s7"))
def t(name, f):
    t0 = time.time(); r = f(); print(f"{name}: {time.time()-t0:.1f} s", flush=True); return r
ch, cl = t("lift", lambda: cd.lift(s, zh, zl))
t("real newton", lambda: s.newton(zh, zl))
t("factor_c", lambda: s.factor_c(ch, cl, 0.0, 0.0))
Hs, Ls = t("jet nout 2", lambda: s.residual_jet_c([ch], [cl], 2, 0.0, 0.0, 0, 0))
t("lu_solve", lambda: s.lu_solve(-np.asarray(Hs[1]), -np.asarray(Ls[1])))
