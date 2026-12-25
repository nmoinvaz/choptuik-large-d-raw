"""step_harm.py A.npz B.npz: |B - A| of form S's unknowns by group and harmonic (the largest harmonics of each)."""
import sys
import numpy as np
import form_s as fs
from harm import harm, is_odd
from octo_corrector import load_o

a, ma = load_o(sys.argv[1])
b, _ = load_o(sys.argv[2])
M, K = int(ma["M"]), len(ma["nodes"])
d = (np.asarray(b[0]) - np.asarray(a[0])) + (np.asarray(b[1]) - np.asarray(a[1]))
print(f"Delta change {d[-1]:+.2e}")
for name, sl in fs.groups_s(M, K).items():
    h = harm(d[sl], is_odd(name))
    top = sorted(h, key=lambda k: -h[k])[:4]
    print(f"{name:5s} max {np.abs(d[sl]).max():.1e}  harmonics " + " ".join(f"{k}:{h[k]:.1e}" for k in top))
