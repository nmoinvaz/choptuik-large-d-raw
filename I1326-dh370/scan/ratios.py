"""ratios.py STATE...: p1's odd harmonics |c(k)| of a form S state and the ratios c(k+2)/c(k) (k 5 to the grid top)"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1326h/hp"))
import numpy as np, mpmath as mp
from octo_corrector import load_o
for path in sys.argv[1:]:
    z8, meta = load_o(path); M = int(meta["M"])
    with mp.workdps(50):
        f = [sum(mp.mpf(float(np.asarray(q)[i])) for q in z8) for i in range(M)]
        c = {h: sum(f[j] * mp.expj(-h * mp.pi * j / M) for j in range(M)) / M for h in range(1, M, 2)}
    print(path.split("scan/full/")[-1], "D", meta["D_str"], "kfreeze", meta.get("kfreeze"))
    print(" k:  " + " ".join(f"{h:>9d}" for h in range(5, M - 1, 4)))
    print(" |c| " + " ".join(f"{float(abs(c[h])):9.2e}" for h in range(5, M - 1, 4)))
    print(" r   " + " ".join(f"{float(abs(c[h + 2] / c[h])):9.3f}" for h in range(5, M - 1, 4)))
