"""The weakest singular directions of form S's full system (harmonics to kfreeze) at form-S states, with the state's own horizon variable:
cond_s.py THREADS KFREEZE STATE.npz...   (form_s.py cond takes form-A states and the plain horizon variable only)"""
import os, sys, time
sys.path.insert(0, os.getcwd())
import mpmath as mp
import numpy as np
from form_s import make_solver_s, weakest
from octo_corrector import load_o
from pinning import band_coeffs
thr, kf = int(sys.argv[1]), int(sys.argv[2])
for path in sys.argv[3:]:
    z8, meta = load_o(path)
    M, nodes = int(meta["M"]), list(meta["nodes"]); K = len(nodes)
    with mp.workdps(60):
        D = mp.mpf(meta["D_str"])
    s = make_solver_s(D, M, nodes, kfreeze=kf, kt=meta.get("kt", 36), kc=meta["kc"], ks=meta["ks"], threads=thr, segs=meta["segs"], mob=meta.get("hmob", 0.0))
    t = time.time()
    z = [np.ascontiguousarray(p) for p in z8]
    d, F, pmin, pmax = s.newton_s(z)
    L = len(z[0]); Fv = np.asarray(F[0]) + np.asarray(F[1]); zero = np.zeros(L)
    solve = lambda v, tr: np.asarray(s.olu_solve([np.ascontiguousarray(v)] + [zero] * 7, tr)[0])
    eD = np.zeros(L); eD[-1] = 1.0; g = solve(eD, True)
    print(f"{os.path.basename(path)}: D {float(D):.6g} kfreeze {kf} ks {meta['ks']} L {L} LU {time.time() - t:.0f} s, max|F| {np.abs(Fv).max():.2e}, step {np.abs(np.asarray(d[0])).max():.2e}, "
          f"Delta's gain {np.abs(g).sum():.2e}, dDelta {-(g @ Fv):+.3e}, pivot ratio {pmax / pmin:.2e}", flush=True)
    for sig, x in weakest(solve, L, 8, 6, 4):
        co = band_coeffs(x[:M], np.zeros(M), M, list(range(1, 32, 2))); amps = [abs(a) + abs(b) for a, b in co]
        print(f"   sigma {sig:.3e} |Delta comp| {abs(x[-1]):.1e} p1 part {np.linalg.norm(x[:M]):.1e} (harmonic {2 * int(np.argmax(amps)) + 1})", flush=True)
