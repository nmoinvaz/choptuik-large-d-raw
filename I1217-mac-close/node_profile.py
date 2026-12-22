"""Amplitude of the stored weak vectors x_1 at each node, over the centre's: where the transported centre data is damped.
Post hoc, no rule.   python node_profile.py IN [--mutate]   (--mutate: random vectors, which must not be centre data)"""
import json, os, sys
import numpy as np
src = sys.argv[1]
W = "I1153-mm5/out/weak/"
F = 0.000157, 0.000313, 0.000625, 0.00125, 0.0025, 0.005, 0.01, 0.02, 0.05, 0.1, 0.16, 0.23, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.975
CASES = [("3.04315", "fixed tilt", "t343_D3.04315_M384", F), ("3.0320", "fixed tilt", "k_q384_D3.0320_M384", F),
         ("3.0280", "node 0.01 out", "k_rn384_D3.0280_M384", tuple(x for x in F if x != 0.01)),
         ("3.0220", "node 0.01 out", "k7_rn384_D3.0220_M384", tuple(x for x in F if x != 0.01))]
bad = 0
for D, chart, f, nodes in CASES:
    z = np.load(os.path.join(src, W + f + "_X.npz"))
    x, M, K = z["X"][:, 0], int(z["M"]), len(nodes)
    assert len(x) == 4 * M * (K + 1) + 1, (f, len(x), K)
    if "--mutate" in sys.argv:
        x = np.random.default_rng(1).standard_normal(len(x))
    c = np.linalg.norm(x[:2 * M])
    a = {n: float(np.linalg.norm(x[2 * M + 4 * M * b:2 * M + 4 * M * (b + 1)]) / c) for b, n in enumerate(nodes)}
    ok = c / np.linalg.norm(x) > 0.99
    bad += not ok
    print(f"D {D} {chart:14s} sigma_1 {z['sigma_exact'][0]:.3e}  node/centre: " + "  ".join(f"{n:g}: {a[n]:.1e}" for n in nodes if 0.0025 <= n <= 0.1 or n == 0.975 or n == nodes[0])
          + f"  largest {max(a.values()):.1e}, all together {np.linalg.norm(x[2 * M:]) / c:.1e}" + ("" if ok else "  NOT centre data"))
sys.exit(1 if bad else 0)
