"""#1107: max|F| at a degree-0 start (STATE switched to E_TARGET's kr) as Delta runs from the state's value to the
series' at E_TARGET. usage: dscan.py OUT STATE E_TARGET"""
import sys, argparse
sys.path.insert(0, "/home/nathan/Source/choptuik-1107/hp/i1107")
import numpy as np, mpmath as mp
import ddarr as Q
from negn_dd import ProblemDD
from negn_march import load_state, make, dd_scalar
from negn_pin import load_series, series
mp.mp.dps = 40
out, path, et = sys.argv[1], sys.argv[2], float(sys.argv[3])
prob, cfg = make(out, argparse.Namespace(mutate=None))
z, e, kr = load_state(path)
iD = prob.iD
A = load_series("/home/nathan/i1107-in/real_D16x.json", 13)
e_t = ProblemDD.off_resonance(et, float(e[0]))
ee = dd_scalar(e_t)
prob.kr = None
with np.errstate(over="ignore", invalid="ignore"):
    z0 = prob.switch_kr(Q.dd(z[0][:iD + 1] + z[1][:iD + 1]), ee, ProblemDD.kr_for(e_t))
d0, d1 = prob.delta(z0), series(A, e_t)
print("e_t %.6f: Delta(start) %s, series %s; z0[iD] %r" % (e_t, mp.nstr(d0, 15), mp.nstr(d1, 15), z0[0][iD]))
for t in (0, 0.25, 0.5, 0.75, 0.9, 1.0):
    zz = (z0[0].copy(), z0[1].copy())
    dp = Q.from_mp(d0 + t * (d1 - d0))
    zz[0][iD], zz[1][iD] = float(dp[0]), float(dp[1])
    try:
        with np.errstate(over="ignore", invalid="ignore"):
            F = prob.residual(zz, ee)
        print("t %.2f Delta %s: max|F| %.2e" % (t, mp.nstr(prob.delta(zz), 15), float(np.max(np.abs(F[0] + F[1])))))
    except Exception as ex:
        print("t %.2f Delta %s: raised %s" % (t, mp.nstr(prob.delta(zz), 15), repr(ex)[:80]))
