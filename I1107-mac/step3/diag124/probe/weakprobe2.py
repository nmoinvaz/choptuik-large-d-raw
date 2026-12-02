"""#1107: are the weak directions at a converged n < 0 state null? At the state z (max|F| ~ 1e-27):
- the FD Jacobian's singular values at two difference steps (1e-10 and 1e-8 relative): a value that moves with the
  step is the difference formula's error, not the problem's;
- along the 8 weakest right vectors v and the 2 strongest (the control, which must show max|F| ~ s eps):
  max|F(z + eps v)| for eps 1e-8, 1e-6, 1e-4, against s eps; and Delta's component of v.
A null direction with v_Delta != 0 means Delta is not determined at this e in double-double.
usage: weakprobe2.py OUT STATE.npz"""
import sys, argparse
sys.path.insert(0, "/Users/nathan/Source/choptuik-1107/hp/i1107")
import numpy as np
import ddarr as Q
from negn_dd import Jac
from negn_march import load_state, make

out, path = sys.argv[1], sys.argv[2]
prob, cfg = make(out, argparse.Namespace(mutate=None))
z, e, kr = load_state(path)
prob.kr = kr
nP, M, iD = prob.nP, prob.M, prob.iD
F0 = prob.residual(z, e)
print("state %s  e %.9f n %.3f kr %s  max|F| %.1e  nz %d" % (path.rsplit("/", 1)[-1], float(e[0]), 1 / float(e[0]), kr,
      float(np.max(np.abs(F0[0] + F0[1]))), len(z[0])), flush=True)
jac = Jac(prob, 2)
J = jac(z, e)
base_steps = jac.steps
jac.steps = lambda zz, ee: (1e2 * base_steps(zz, ee)[0], base_steps(zz, ee)[1])
J8 = jac(z, e)
jac.close()
U, S, Vt = np.linalg.svd(J[0] + J[1])
S8 = np.linalg.svd(J8[0] + J8[1], compute_uv=False)
print("s_max %.2e (h 1e-10) %.2e (h 1e-8)" % (S[0], S8[0]))
print("smallest 16, h 1e-10: %s" % " ".join("%.1e" % v for v in S[-16:]))
print("smallest 16, h 1e-8 : %s" % " ".join("%.1e" % v for v in S8[-16:]), flush=True)
blocks = (("a", slice(0, nP)), ("c0", slice(nP, nP + M)), ("Mh", slice(nP + M, iD)), ("D", slice(iD, iD + 1)),
          ("W", slice(iD + 1, None)))
for i in list(range(1, 9)) + [len(S), len(S) - 1]:
    v = Vt[-i]
    comp = " ".join("%s %.2f" % (nm, np.linalg.norm(v[sl])) for nm, sl in blocks)
    row = []
    for eps in (1e-8, 1e-6, 1e-4):
        zp = Q.add(z, (eps * v, np.zeros_like(v)))
        try:
            with np.errstate(over="ignore", invalid="ignore"):
                F = prob.residual(zp, e)
            fm = float(np.max(np.abs(F[0] + F[1])))
        except (ValueError, FloatingPointError, ZeroDivisionError):
            fm = float("nan")
        row.append("%.0e: %.1e (s*eps %.1e)" % (eps, fm, S[-i] * eps))
    print("v[%d] s %.1e  v_Delta %+.2e  [%s]  %s" % (len(S) - i, S[-i], v[iD], comp, "; ".join(row)), flush=True)
