"""Add a random relative perturbation to the unknowns of a state: z -> z + eps |z|_2 g/|g|_2 (g standard normal, all unknowns but
Delta, fixed seed), lo parts kept. Usage: perturb.py IN.npz OUT.npz EPS [SEED]. |A - B|_2 / |z|_2 of order (g)'s seed against converged is 1.2e-3."""
import sys, json, numpy as np
a = np.load(sys.argv[1], allow_pickle=True); zh, zl, meta = a["zh"].copy(), a["zl"], str(a["meta"])
eps = float(sys.argv[3]); seed = int(sys.argv[4]) if len(sys.argv) > 4 else 20261211
g = np.random.default_rng(seed).normal(size=len(zh) - 1); g /= np.linalg.norm(g)
zh[:-1] += eps * np.linalg.norm(zh[:-1]) * g
np.savez(sys.argv[2], zh=zh, zl=zl, meta=meta)
print("perturbed: |dz|_2 / |z|_2 =", np.linalg.norm(zh[:-1] - a["zh"][:-1]) / np.linalg.norm(a["zh"][:-1]))
