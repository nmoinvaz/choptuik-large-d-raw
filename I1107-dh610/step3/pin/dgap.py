"""#1107: Delta(state) - series(e) at the pinned marches' start states, and max|F| there with Delta set to series(e).
usage: dgap.py OUT STATE [OUT STATE ...]"""
import sys, argparse
sys.path.insert(0, "/home/nathan/Source/choptuik-1107/hp/i1107")
import numpy as np, mpmath as mp
import ddarr as Q
from negn_march import load_state, make
from negn_pin import load_series, series
mp.mp.dps = 40
A = load_series("/home/nathan/i1107-in/real_D16x.json", 13)
args = sys.argv[1:]
for out, path in zip(args[::2], args[1::2]):
    prob, cfg = make(out, argparse.Namespace(mutate=None))
    z, e, kr = load_state(path)
    prob.kr = kr
    iD = prob.iD
    d0, ds = prob.delta(z), series(A, float(e[0]))
    F0 = prob.residual(z, e)
    z1 = (z[0].copy(), z[1].copy())
    dp = Q.from_mp(ds)
    z1[0][iD], z1[1][iD] = dp[0], dp[1]
    F1 = prob.residual(z1, e)
    print("%s e %.6f n %.2f: Delta %.12f series %.12f gap %+.2e; max|F| %.1e -> %.1e with Delta = series" % (
        out.rsplit("/", 1)[-1], float(e[0]), 1 / float(e[0]), float(d0), float(ds), float(d0 - ds),
        float(np.max(np.abs(F0[0] + F0[1]))), float(np.max(np.abs(F1[0] + F1[1])))), flush=True)
