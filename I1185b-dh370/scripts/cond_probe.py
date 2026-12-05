"""lam_fold_fit.py real with lin wrapped: the cond of the search's matrix before and after the power-of-two scaling, every 20th call"""
import sys, json
sys.argv = ["lam_fold_fit.py", "real"]
sys.path.insert(0, "/home/nathan/Source/choptuik-1181s/hp")
import numpy as np
import lam_fold_fit as L
orig = L.lin
st = dict(n=0, raw=[], sc=[], spread=[])
def lin(cols, y, sig, final=False):
    st["n"] += 1
    if not final and st["n"] % 20 == 0:
        M = np.vstack(cols).T / sig[:, None]
        s = np.ldexp(1.0, -np.frexp(np.abs(M).max(axis=0))[1])
        st["raw"].append(np.linalg.cond(M)); st["sc"].append(np.linalg.cond(M * s))
        mx = np.abs(M).max(axis=0); st["spread"].append(mx.max() / mx.min())
    return orig(cols, y, sig, final)
L.lin = lin
L.cmd_real()
r, s, sp = np.array(st["raw"]), np.array(st["sc"]), np.array(st["spread"])
print("calls", st["n"], "sampled", len(r))
print("cond unscaled: median %.3g max %.3g" % (np.median(r), r.max()))
print("cond scaled:   median %.3g max %.3g" % (np.median(s), s.max()))
print("column scale spread: median %.3g max %.3g" % (np.median(sp), sp.max()))
