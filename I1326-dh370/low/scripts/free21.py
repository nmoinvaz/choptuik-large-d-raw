"""max|F| of the system with p1's harmonics up to KF free (kfreeze KF), at released states; harmonic 1..21 of p1
usage: free21.py KF STATE... [--perturb=k:eps]  (perturb: add eps to p1's harmonic-k coefficient, a control that must raise |F|)"""
import sys, os, math
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1326m/hp"))
import numpy as np, mpmath as mp
from octo_corrector import load_o, delta_digits
from form_s import make_solver_s
KF = int(sys.argv[1]); paths = [a for a in sys.argv[2:] if not a.startswith("--")]
pert = [a for a in sys.argv[2:] if a.startswith("--perturb=")]
for path in paths:
    z8, meta = load_o(path)
    M = int(meta["M"]); nodes = list(meta["nodes"])
    with mp.workdps(60):
        D = mp.mpf(meta["D_str"])
    z8 = [np.array(q, dtype=np.float64) for q in z8]
    if pert:
        k, eps = pert[0][10:].split(":"); k = int(k); eps = float(eps)
        th = np.pi * np.arange(M) / M
        z8[0][:M] += eps * np.sin(k * th)
    ks = max(meta["ks"], 500, math.ceil(2 * (float(D) - 2)) + 20)
    s = make_solver_s(D, M, nodes, kt=meta.get("kt", 36), kc=meta["kc"], ks=ks, threads=1, segs=meta["segs"],
                      mob=meta.get("hmob", 0.0), kfreeze=KF)
    F = s.residual_s([np.ascontiguousarray(z8[q]) for q in range(8)])
    c = []
    with mp.workdps(60):
        for k in range(1, 22, 2):
            f = [mp.fsum(mp.mpf(float(q[i])) for q in z8) for i in range(M)]
            ck = abs(sum(f[j] * mp.expj(-k * mp.pi * j / M) for j in range(M)) * 4 / (2 * M))
            c.append(float(ck))
    print(os.path.basename(path), "kfreeze", KF, "max|F| %.3e" % np.abs(np.asarray(F[0]) + np.asarray(F[1])).max(),
          "Delta", delta_digits(z8, 20) if not pert else "", "|p1 harmonics 13,15,17,19,21|", " ".join("%.3e" % x for x in c[6:]), flush=True)
