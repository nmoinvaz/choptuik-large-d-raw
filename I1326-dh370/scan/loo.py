"""loo.py GUESS.npz TRUE.npz: max |z_guess - z_true| over the sum of the eight parts of each unknown (split by field block as
form_s.groups_s), and Delta's difference; --mutate shifts the guess by 1e-6 (the error must show)"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1326h/hp"))
import numpy as np, mpmath as mp
from octo_corrector import load_o
a = [x for x in sys.argv[1:] if not x.startswith("--")]
zg, mg = load_o(a[0]); zt, mt = load_o(a[1])
with mp.workdps(40):
    n = len(zg[0]); d = np.array([float(sum(mp.mpf(float(q[i])) - mp.mpf(float(r[i])) for q, r in zip(zg, zt))) for i in range(n)])
if "--mutate" in sys.argv: d[0] += 1e-6
M = int(mg["M"])
print(f"{os.path.basename(a[0])} vs {os.path.basename(a[1])}: max|dz| {np.abs(d[:-1]).max():.2e}, max|dz| of p1 (first {M}) {np.abs(d[:M]).max():.2e}, dDelta {d[-1]:+.2e}")
