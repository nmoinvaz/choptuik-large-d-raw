"""#1107: the singular values of the Jacobian without Delta's column (as the pinned chord factors it, difference step
1e-8 relative) at a state, Delta set to #1098's series at the state's e or at a target e (the march's degree-0 start).
usage: spec.py OUT STATE [E_TARGET]"""
import sys, argparse
sys.path.insert(0, "/home/nathan/Source/choptuik-1107/hp/i1107")
import numpy as np, mpmath as mp
import ddarr as Q
from negn_dd import Jac, ProblemDD
from negn_march import load_state, make, dd_scalar
from negn_pin import load_series, series
mp.mp.dps = 40
out, path = sys.argv[1], sys.argv[2]
prob, cfg = make(out, argparse.Namespace(mutate=None))
z, e, kr = load_state(path)
prob.kr = kr
iD = prob.iD
if len(sys.argv) > 3:
    e_t = ProblemDD.off_resonance(float(sys.argv[3]), float(e[0]))
    e = dd_scalar(e_t)
    prob.kr = None
    with np.errstate(over="ignore", invalid="ignore"):
        z = prob.switch_kr(Q.dd(z[0][:iD + 1] + z[1][:iD + 1]), e, ProblemDD.kr_for(e_t))
A = load_series("/home/nathan/i1107-in/real_D16x.json", 13)
z = (z[0].copy(), z[1].copy())
dp = Q.from_mp(series(A, float(e[0])))
z[0][iD], z[1][iD] = float(dp[0]), float(dp[1])
F = prob.residual(z, e)
jac = Jac(prob, 2, rel=1e-8)
J = jac(z, e)
jac.close()
Jf = J[0] + J[1]
keep = np.arange(Jf.shape[1]) != iD
S = np.linalg.svd(Jf[:, keep], compute_uv=False)
print("%s e %.6f n %.2f kr %s: max|F| %.2e, s_max %.3e" % (path.rsplit("/", 1)[-1], float(e[0]), 1 / float(e[0]),
      prob.kr, float(np.max(np.abs(F[0] + F[1]))), S[0]))
print("s/s_max, smallest 20: " + " ".join("%.1e" % v for v in (S / S[0])[::-1][:20]))
