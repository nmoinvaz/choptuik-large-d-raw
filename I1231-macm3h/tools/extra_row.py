"""max |F| inside the blocks and the extra (last) row of a state's residual; usage: extra_row.py STATE.npz --hp=<hp dir>"""
import os, sys
import numpy as np
opt = dict(a.lstrip("-").split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
sys.path.insert(0, os.path.abspath(opt["hp"]))
from hpkernel import driver as drv
for p in [a for a in sys.argv[1:] if not a.startswith("--")]:
    zh, zl, m = drv.load(p)
    M = int(m["M"])
    s = drv.make_solver(m["D"], M, nodes=list(m["nodes"]), kt=m["kt"], kc=int(m["kc"]), ks=int(m["ks"]), segs=m["segs"], threads=8)
    Fh, Fl = s.residual(zh, zl)
    F = np.asarray(Fh) + np.asarray(Fl)
    print(os.path.basename(p), "rows", len(F), "blocks max %.3e" % np.abs(F[:-1]).max(), "last row %.3e" % F[-1], "argmax", int(np.argmax(np.abs(F))))
