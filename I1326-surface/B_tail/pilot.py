"""pilot.py STATE: one octo-double residual and one quad-double ("qq") Jacobian step of harmonic 13's target system
(15 to 21 held) at the state's M, as release_ls's first outer step forms them; the times."""
import sys
import time

import mpmath as mp
import numpy as np

from form_s import HeldS, make_solver_s, qj_step
from octo_corrector import delta_digits, load_o
from pinning import band_coeffs, band_field

z8, meta = load_o(sys.argv[1])
M, nodes = int(meta["M"]), list(meta["nodes"])
K = len(nodes)
with mp.workdps(60):
    D = mp.mpf(meta["D_str"])
kw = dict(kt=meta.get("kt", 36), kc=meta["kc"], ks=meta["ks"], threads=6, segs=meta["segs"], mob=meta.get("hmob", 0.0))
held = list(range(15, 22, 2))
s = make_solver_s(D, M, nodes, kfreeze=13, **kw)
co = band_coeffs(np.asarray(z8[0])[:M], np.asarray(z8[1])[:M], M, held, exact=True, rest=[np.asarray(p)[:M] for p in z8[2:]])
s = HeldS(s, M, K, band_field(co, held, M, parts=8))
print(f"D {meta['D_str']} M {M} nodes {K} ks {meta['ks']} kc {meta['kc']} unknowns {len(z8[0])} Delta {delta_digits(z8, 40)}", flush=True)
t = time.time()
F = s.residual_s([np.ascontiguousarray(z8[q]) for q in range(8)])
print(f"residual: |F| {np.abs(np.asarray(F[0]) + np.asarray(F[1])).max():.3e}, {time.time() - t:.0f} s", flush=True)
t = time.time()
d = qj_step(s, z8, F, parts=4, solve="qd")
print(f"qq Jacobian and solve: {time.time() - t:.0f} s, step's dDelta {float(np.asarray(d[0])[-1]):+.3e}", flush=True)
