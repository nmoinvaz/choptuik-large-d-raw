"""#1107: where a degree-0 start goes non-finite: the state at its own e, then switched to the target e's kr.
usage: nanstart.py OUT STATE E_TARGET"""
import sys, argparse, traceback
sys.path.insert(0, "/home/nathan/Source/choptuik-1107/hp/i1107")
import numpy as np
import ddarr as Q
from negn_dd import ProblemDD
from negn_march import load_state, make, dd_scalar
out, path, et = sys.argv[1], sys.argv[2], float(sys.argv[3])
prob, cfg = make(out, argparse.Namespace(mutate=None))
z, e, kr = load_state(path)
prob.kr = kr
iD = prob.iD
F = prob.residual(z, e)
print("state %s e %.6f kr %s: len z %d, iD %d, max|F| %.2e, max|z| %.2e" % (path.rsplit("/", 1)[-1], float(e[0]), kr,
      len(z[0]), iD, float(np.max(np.abs(F[0] + F[1]))), float(np.max(np.abs(z[0])))))
e_t = ProblemDD.off_resonance(et, float(e[0]))
kn = ProblemDD.kr_for(e_t)
print("target e %.6f n %.3f kr %s" % (e_t, 1 / e_t, kn))
for label, kr_try in (("same kr", kr), ("target kr", kn)):
    try:
        prob.kr = None
        ee = dd_scalar(e_t)
        with np.errstate(over="ignore", invalid="ignore"):
            zz = prob.switch_kr(Q.dd(z[0][:iD + 1] + z[1][:iD + 1]), ee, kr_try)
        print(label, "switch_kr: finite %s, max|z| %.2e, W part %s" % (bool(np.all(np.isfinite(zz[0]))),
              float(np.nanmax(np.abs(zz[0]))), zz[0][iD + 1:]))
        F = prob.residual(zz, ee)
        print(label, "max|F| %.2e" % float(np.max(np.abs(F[0] + F[1]))))
    except Exception as ex:
        print(label, "raised:", repr(ex)[:200])
        traceback.print_exc(limit=6)
