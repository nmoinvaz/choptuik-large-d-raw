"""#1107: at a degree-0 start with Delta near the series' value, which stage of the residual goes non-finite.
usage: dscan2.py OUT STATE E_TARGET"""
import sys, argparse
sys.path.insert(0, "/home/nathan/Source/choptuik-1107/hp/i1107")
import numpy as np, mpmath as mp
import ddarr as Q
from negn_dd import ProblemDD, TWO_PI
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
d1 = series(A, e_t)
fin = lambda a: bool(np.all(np.isfinite(a[0])))  # noqa: E731
for off in (-1e-3, -1e-6, -1e-9, 0.0, 1e-9, 1e-6):
    zz = (z0[0].copy(), z0[1].copy())
    dp = Q.from_mp(d1 + off)
    zz[0][iD], zz[1][iD] = float(dp[0]), float(dp[1])
    n, eq = prob.coeffs(ee)
    P1, c0, Mh, Delta, W = prob.unpack(zz)
    om = Q.div(TWO_PI, Delta)
    with np.errstate(over="ignore", invalid="ignore"):
        Sh = prob.horizon_series(Mh, om, n, eq)
        Ph, Mhh, Ch, tail_h = prob.horizon_eval(Sh, prob.uh)
        msg = "Sh finite %s, Ph %s Mhh %s Ch %s, max|Ph| %.2e" % (
            all(fin(v) for v in Sh.values() if isinstance(v, tuple)), fin(Ph), fin(Mhh), fin(Ch),
            float(np.nanmax(np.abs(Ph[0]))))
        try:
            prob.step_in(Ph, Mhh, Ch, om, n, eq)
            msg += "; step_in ok"
        except Exception as ex:
            msg += "; step_in raised " + repr(ex)[:60]
    print("Delta series %+.0e (Delta[0] %r, [1] %r): %s" % (off, Delta[0], Delta[1], msg))
