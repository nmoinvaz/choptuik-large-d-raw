#!/usr/bin/env python3
"""max |F| per F block (0 centre, 1..K-1 Taylor steps, K horizon) and the phase row of planned states, at the state's kc and at
--kc=N:  python block_table.py STATE.npz [STATE.npz ...] [--kc=N] [--threads=2]"""
import sys
import numpy as np
from hpkernel import driver as drv
kc = next((int(a.split("=")[1]) for a in sys.argv if a.startswith("--kc=")), None)
thr = int(next((a.split("=")[1] for a in sys.argv if a.startswith("--threads=")), 2))
for p in [a for a in sys.argv[1:] if not a.startswith("--")]:
    zh, zl, m = drv.load(p)
    M = int(m["M"])
    s = drv.make_solver(m["D"], M, nodes=list(m["nodes"]), kt=m["kt"], kc=kc or m["kc"], ks=m["ks"], segs=m["segs"], threads=thr)
    Fh, Fl = s.residual(zh, zl)
    F = np.abs(np.asarray(Fh) + np.asarray(Fl))
    nb = (len(F) - 1) // (4 * M)
    print(f"D {m['D']} M {M} kc {kc or m['kc']}: " + "  ".join(f"b{b}={F[b*4*M:(b+1)*4*M].max():.2e}" for b in range(nb)) + f"  phase={F[-1]:.2e}")
