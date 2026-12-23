import sys, faulthandler
faulthandler.enable()
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import numpy as np
import complexd_check as cc
cc.OUT = "/home/nathan/Source/out-1236"
s, zh, zl = cc.fixture(32, cc.OUT)
zh, zl = np.array(zh), np.array(zl)
import complexd as cd
ch, cl = cd.lift(s, zh, zl)
print("newton_c", flush=True)
s.newton_c(ch, cl, 0.0, 0.0, 0)
print("newton", flush=True)
s.newton(zh, zl)
print("jet", flush=True)
Hs, Ls = s.residual_jet([zh], [zl], 2, 0)
print("lu_solve", flush=True)
x = s.lu_solve(-np.asarray(Hs[1]), -np.asarray(Ls[1]))
print("ok", flush=True)
