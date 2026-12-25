"""stage 0: the stored 48-point state at D 46 must give its stored Delta to 1e-9, and the build's residual must run on it.

    python stage0_check.py STATE.npz STORED_DELTA     (exit 0 when |Delta - STORED_DELTA| < 1e-9)
The control is a STORED_DELTA off by 1e-8: it must exit 1. The residual (quad-double, every harmonic of p1 free) is printed
for information: the state holds p1's harmonics above 5 by quotients, so a small residual is not a pass condition."""
import sys
import numpy as np
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s5/hp")
import hpkernel
from ladder_solve import setup
from octo_corrector import load_o

path, want = sys.argv[1], float(sys.argv[2])
z, meta = load_o(path)
got = sum(float(np.asarray(v)[-1]) for v in z[:4])
c = setup(meta, meta["D_str"], 23, int(meta["ks"]), 1, z[0])
f = c.F([np.ascontiguousarray(np.asarray(q)) for q in z[:4]])
print(f"hpkernel {hpkernel.isa()}  D {meta['D_str']}  M {meta['M']}  state Delta {got:.12f}  stored {want:.12f}  diff {got-want:+.2e}  "
      f"max|F| {float(np.abs(np.asarray(f[0])).max()):.2e}")
sys.exit(0 if abs(got - want) < 1e-9 else 1)
