"""#1107: jP 9's failed try, reproduced: pinc_0002 (n = -63.65) to e -0.016336, degree 0, Delta = series, tau 4e-6,
fresh factors; prints the traceback where the solve goes non-finite.
usage: nanpin.py OUT STATE E_TARGET"""
import sys, argparse, traceback, json
sys.path.insert(0, "/home/nathan/Source/choptuik-1107/hp/i1107")
import numpy as np
import ddarr as Q
from negn_dd import Jac, ProblemDD
from negn_march import load_state, make, dd_scalar
from negn_pin import load_series, series, pinned_solve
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
a = argparse.Namespace(tau=4e-6, tau_free=1e-13, null_tol=1e-14, tol=1e-25, its=30, halve=6, refresh=2, dgain=1e-8)
jac = Jac(prob, 2, rel=1e-8)
try:
    zz, nF, info, fac = pinned_solve(prob, jac, z0, ee, series(A, e_t), a, print)
    print("done: F %.2e rDF %.2e" % (nF, info["rDF"]))
except Exception:
    traceback.print_exc()
jac.close()
