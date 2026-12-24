"""cmin.py STATE... [--mutate]: min over tau of (c - x)/x at every node of a form S state (sonic_valley.cont_min on c).
--mutate takes the grid minimum instead; the two must differ on a real state, so exit 1 if they agree (control)."""
import os, sys, json
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1326h/hp"))
import numpy as np
from octo_corrector import load_o
from sonic_valley import cont_min
mut = "--mutate" in sys.argv
rc = 0
for path in [a for a in sys.argv[1:] if not a.startswith("--")]:
    z8, meta = load_o(path)
    M, nodes = int(meta["M"]), list(meta["nodes"])
    z = np.asarray(sum(np.asarray(q, dtype=float) for q in z8[:4]) if False else np.asarray(z8[0], float) + np.asarray(z8[1], float))
    cols = []
    for i, x in enumerate(nodes):
        b = 2 * M + 3 * M * i
        c = z[b + 2 * M:b + 3 * M]
        g, _ = cont_min(c, mutate="grid")
        k, _ = cont_min(c)
        if mut:
            if abs(g - k) < 1e-12:
                rc = 1
            k = g
        cols.append((k - x) / x)
    print(json.dumps(dict(D=meta["D_str"], M=M, mutate=mut, cmin_rel=[float(f"{v:.6g}") for v in cols], nodes=nodes)))
sys.exit(rc)
