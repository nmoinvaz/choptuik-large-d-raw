import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import numpy as np
import complexd as cd
import s9_check as sc
s, zh, zl, M = sc.stored(sys.argv[1], 4)
ch, cl = cd.lift(s, zh, zl)
n = len(ch)
for eta in (0.03, 0.035, 0.04, 0.045, 0.05, 0.055, 0.0625, 0.07, 0.08, 0.1):
    fh = np.abs(np.asarray(s.residual_c(ch, cl, eta, 0.0)[0]))
    g = np.zeros(n // (8 * M) + 1)
    for r in range(n - 2):
        g[r // (8 * M)] = max(g[r // (8 * M)], fh[r])
    print(f"M {M} eta {eta:g}: max {fh.max():.2e}; per interval", " ".join(f"{x:.1e}" for x in g[:-1]), flush=True)
