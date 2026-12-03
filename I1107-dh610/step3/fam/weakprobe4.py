"""#1107: does the n < 0 family survive a converged horizon series? weakprobe3.py's test (NEG_N.md 2.7) at the horizon
order KS: at a converged state z, displace by eps along a right vector v of the difference Jacobian (step 1e-8 relative),
re-solve in the strong subspace (s >= 1e-9 s_max, the weak directions held) by chord steps, and report max|F| at KS,
max|F| re-evaluated at KS + 60 (the truncation check), the horizon tail at KS, and Delta - Delta(z).
- a family of the ODE problem: max|F| at KS and KS + 60 both return to the floor, the tail stays small, and Delta moves by
  eps v_Delta;
- a family of the truncation only: the re-solved members' KS + 60 residual or tail grows with eps;
- the control, a strong vector: the chord undoes the displacement (Delta returns to Delta(z)).
usage: weakprobe4.py OUT STATE.npz KS"""
import sys, json, os
sys.path.insert(0, "/home/nathan/Source/choptuik-1107-frat/hp/i1107")
import numpy as np
import ddarr as Q
from negn_dd import Jac, ProblemDD
from negn_march import load_state

out, path, KS = sys.argv[1], sys.argv[2], int(sys.argv[3])
cfg = json.load(open(os.path.join(out, "config.json")))


def mk(ks):
    return ProblemDD(M=cfg["M"], kc=cfg["kc"], ks=ks, xm=cfg["xm"], jP=cfg.get("jP"), xh=cfg.get("xh"),
                     nsteps=cfg.get("nsteps", 1), kt=cfg.get("kt", 80))


prob, chk = mk(KS), mk(KS + 60)
z, e, kr = load_state(path)
prob.kr = chk.kr = kr
iD = prob.iD
d0 = prob.delta(z)


def ev(p, zz):
    F, dg = p.residual(zz, e, diag=True)
    return F[0] + F[1], dg


f0, dg0 = ev(prob, z)
print("state %s  e %.9f n %.3f  ks %d: max|F| %.1e, tail_h %.1e; ks %d: max|F| %.1e  Delta %s" % (
    path.rsplit("/", 1)[-1], float(e[0]), 1 / float(e[0]), KS, float(np.max(np.abs(f0))), dg0["tail_h"], KS + 60,
    float(np.max(np.abs(ev(chk, z)[0]))), d0), flush=True)
jac = Jac(prob, 2, rel=1e-8)
J = jac(z, e)
jac.close()
U, S, Vt = np.linalg.svd(J[0] + J[1])
strong = S >= 1e-9 * S[0]
Us, Ss, Vs = U[:, strong], S[strong], Vt[strong].T
print("s_max %.2e, %d weak below 1e-9 s_max" % (S[0], int((~strong).sum())), flush=True)


def chord(zz, its=30):
    f = ev(prob, zz)[0]
    hist = [float(np.max(np.abs(f)))]
    for _ in range(its):
        dz = -(Vs @ ((Us.T @ f) / Ss))
        zz = Q.add(zz, (dz, np.zeros_like(dz)))
        f = ev(prob, zz)[0]
        hist.append(float(np.max(np.abs(f))))
        if hist[-1] < 1e-26 or hist[-1] > 0.5 * hist[-2]:
            break
    return zz, hist


for i in (1, 2, 3, len(S)):
    v = Vt[-i]
    for eps in (1e-6, 1e-4, 1e-3):
        try:
            with np.errstate(over="ignore", invalid="ignore"):
                zz, hist = chord(Q.add(z, (eps * v, np.zeros_like(v))))
                f1, dg1 = ev(prob, zz)
                fc = ev(chk, zz)[0]
            print("v[%d] s %.1e v_Delta %+.3f eps %.0e: ks %d max|F| %.1e -> %.1e (%d steps), tail_h %.1e; ks %d max|F| %.1e;"
                  " Delta - Delta(z) %+.3e (eps v_Delta %+.3e)" % (
                      len(S) - i, S[-i], v[iD], eps, KS, hist[0], hist[-1], len(hist) - 1, dg1["tail_h"], KS + 60,
                      float(np.max(np.abs(fc))), float(prob.delta(zz) - d0), eps * v[iD]), flush=True)
        except Exception as ex:
            print("v[%d] eps %.0e: raised %s" % (len(S) - i, eps, repr(ex)[:80]), flush=True)
