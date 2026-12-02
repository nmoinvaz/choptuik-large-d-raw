"""#1107: family or degenerate root? At a converged state z, displace by eps along a right vector v of the FD
Jacobian (difference step 1e-8 relative), then re-solve in the strong subspace only (s >= 1e-9 s_max; the weak
directions held, as phase 1 of negn_dd.newton) by chord steps, and report max|F| and Delta - Delta(z).
- a null vector of a curved family of roots: max|F| returns to the floor (~1e-27) and Delta moves by about eps v_Delta;
- a degenerate isolated root: max|F| stays near kappa eps^2;
- the control, a strong vector: the chord undoes the displacement (Delta returns to Delta(z)).
usage: weakprobe3.py OUT STATE.npz"""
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
iD = prob.iD
d0 = prob.delta(z)
F0 = prob.residual(z, e)
print("state %s  e %.9f n %.3f  max|F| %.1e  Delta %s" % (path.rsplit("/", 1)[-1], float(e[0]), 1 / float(e[0]),
      float(np.max(np.abs(F0[0] + F0[1]))), d0), flush=True)
jac = Jac(prob, 2)
base_steps = jac.steps
jac.steps = lambda zz, ee: (1e2 * base_steps(zz, ee)[0], base_steps(zz, ee)[1])
J = jac(z, e)
jac.close()
U, S, Vt = np.linalg.svd(J[0] + J[1])
strong = S >= 1e-9 * S[0]
Us, Ss, Vs = U[:, strong], S[strong], Vt[strong].T
print("s_max %.2e, %d weak below 1e-9 s_max" % (S[0], int((~strong).sum())), flush=True)


def chord(zz, its=30):
    F = prob.residual(zz, e)
    f = F[0] + F[1]
    hist = [float(np.max(np.abs(f)))]
    for _ in range(its):
        dz = -(Vs @ ((Us.T @ f) / Ss))
        zz = Q.add(zz, (dz, np.zeros_like(dz)))
        F = prob.residual(zz, e)
        f = F[0] + F[1]
        hist.append(float(np.max(np.abs(f))))
        if hist[-1] < 1e-26 or hist[-1] > 0.5 * hist[-2]:
            break
    return zz, hist


for i in (1, 2, 3, len(S)):
    v = Vt[-i]
    for eps in (1e-6, 1e-4, 1e-3):
        zp = Q.add(z, (eps * v, np.zeros_like(v)))
        zz, hist = chord(zp)
        dd = prob.delta(zz) - d0
        print("v[%d] s %.1e v_Delta %+.3f  eps %.0e: max|F| %.1e -> %.1e in %d chord steps; Delta - Delta(z) %+.3e "
              "(eps v_Delta %+.3e)" % (len(S) - i, S[-i], v[iD], eps, hist[0], hist[-1], len(hist) - 1, float(dd),
                                       eps * v[iD]), flush=True)
