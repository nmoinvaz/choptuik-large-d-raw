"""#1107: the full Jacobian (Delta's column kept; difference step 1e-8 relative) at a state: its smallest singular values
s/s_max, the residual's component along each left vector |u^T f|, and Delta's share of each right vector v_Delta.
usage: spec2.py OUT STATE [K]"""
import sys, argparse
sys.path.insert(0, "/home/nathan/Source/choptuik-1107-pin0/hp/i1107")
import numpy as np
from negn_dd import Jac
from negn_march import load_state, make
out, path = sys.argv[1], sys.argv[2]
K = int(sys.argv[3]) if len(sys.argv) > 3 else 20
prob, cfg = make(out, argparse.Namespace(mutate=None))
z, e, kr = load_state(path)
prob.kr = kr
F = prob.residual(z, e)
f = F[0] + F[1]
jac = Jac(prob, 2, rel=1e-8)
J = jac(z, e)
jac.close()
U, S, Vt = np.linalg.svd(J[0] + J[1])
print("%s e %.6f n %.2f: max|F| %.2e, s_max %.3e, nz %d" % (path.rsplit("/", 1)[-1], float(e[0]), 1 / float(e[0]),
      float(np.max(np.abs(f))), S[0], len(S)))
print("  i   s/s_max    |u^T f|    v_Delta")
for i in range(len(S) - 1, max(len(S) - 1 - K, -1), -1):
    print("%3d   %.2e   %.2e   %+.3e" % (i, S[i] / S[0], abs(U[:, i] @ f), Vt[i, prob.iD]))
