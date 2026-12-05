"""lam_fold_fit.py planted with lin wrapped: the search's calls that the power-of-two rule leaves unscaled (|e| > 500) and the cond after an exact
ldexp of every column, every 5th call"""
import json
import sys

RAW = "/home/nathan/Source/choptuik-large-d-raw"
sys.argv = ["lam_fold_fit.py", "planted", RAW]
sys.path.insert(0, "/home/nathan/Source/choptuik-1181s/hp")
import numpy as np
import lam_fold_fit as L

orig = L.lin
st = dict(n=0, wild=0, samples=[], wild_ex=[], sc_all=[], nonfinite=0)


def lin(cols, y, sig, final=False):
    st["n"] += 1
    if not final:
        M = np.vstack(cols).T / sig[:, None]
        mx = np.abs(M).max(axis=0)
        fin = bool(np.all(np.isfinite(M)))
        if not fin:
            st["nonfinite"] += 1
        else:
            e = np.frexp(mx)[1]
            wild = bool(np.any(np.abs(e) > 500))
            st["wild"] += wild
            if wild or st["n"] % 5 == 0:
                Ms = np.ldexp(M, -e[None, :])
                c = np.linalg.cond(Ms)
                st["sc_all"].append(c)
                if wild and len(st["wild_ex"]) < 8:
                    st["wild_ex"].append((e.tolist(), float(c)))
                if c > 1e12 and len(st["samples"]) < 12:
                    st["samples"].append((st["n"], e.tolist(), float(c), bool(wild)))
    return orig(cols, y, sig, final)


L.lin = lin
L.cmd_planted(RAW)
c = np.array(st["sc_all"])
print("calls", st["n"], "nonfinite M", st["nonfinite"], "wild (some |e| > 500)", st["wild"], "sampled", len(c))
print("cond after exact ldexp: median %.3g, p99 %.3g, max %.3g, count > 1e12: %d" % (np.median(c), np.percentile(c, 99), c.max(), (c > 1e12).sum()))
for x in st["wild_ex"]:
    print("wild", x)
for x in st["samples"]:
    print("cond>1e12", x)
