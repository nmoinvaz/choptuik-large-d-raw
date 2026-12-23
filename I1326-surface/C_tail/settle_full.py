"""settle_full.py STATE OUT: the inner system of harmonic 13 (13 to 21 held at STATE's values) solved from STATE by
undamped Newton, with form_s.py's held system and quad-double step (release_ls --settle 1's, without its line search).
The control's moved start needs it: with max |F| made to fall at every step, the line search cuts each step to 1/64 along
the nearly flat direction once Newton is on the solution family. Exit 1 when max |F| does not get below 1e-40."""
import sys
import time

import numpy as np
from mpmath import mp
from multidouble import od_axpy

import form_s as fs
from octo_corrector import delta_digits, load_o, o8, save_o
from pinning import band_coeffs, band_field

z8, meta = load_o(sys.argv[1])
z8 = o8(z8)
M, nodes = int(meta["M"]), list(meta["nodes"])
with mp.workdps(60):
    D = mp.mpf(meta["D_str"])
held = list(range(13, 22, 2))
s0 = fs.make_solver_s(D, M, nodes, kfreeze=11, kt=meta.get("kt", 36), kc=meta["kc"], ks=meta["ks"], threads=6,
                      segs=meta["segs"], mob=meta.get("hmob", 0.0))
co = band_coeffs(np.asarray(z8[0])[:M], np.asarray(z8[1])[:M], M, held, exact=True,
                 rest=[np.asarray(p)[:M] for p in z8[2:]])
s = fs.HeldS(s0, M, len(nodes), band_field(co, held, M, parts=8))
print(f"moved start Delta {delta_digits(z8, 40)}", flush=True)


def resid(z):
    F = s.residual_s([np.ascontiguousarray(z[q]) for q in range(8)])
    return F, float(np.abs(np.asarray(F[0]) + np.asarray(F[1])).max())


F, nF = resid(z8)
for it in range(30):
    if nF <= 1e-48:
        break
    t0, before = time.time(), nF
    d, gain = fs.qj_step(s, z8, F, gain=True, parts=4, solve="qd")
    z8 = o8(od_axpy(1.0, *d, *z8))
    F, nF = resid(z8)
    print(f"it {it}: |F| {before:.3e} -> {nF:.3e}, |dz| {np.abs(d[0]).max():.2e}, dDelta {d[0][-1]:+.3e}, gain "
          f"{gain:.2e}, {time.time() - t0:.0f} s, Delta {delta_digits(z8, 40)}", flush=True)
    save_o(sys.argv[2][:-4] + "_step.npz", z8, meta)
    if not nF < 1e-8:
        sys.exit("diverged")
    if nF < 1e-40 and before < 10 * nF:
        break
if not nF < 1e-40:
    sys.exit(f"not converged: |F| {nF:.3e}")
save_o(sys.argv[2], z8, meta)
print(f"settled: |F| {nF:.3e}, Delta {delta_digits(z8, 40)}", flush=True)
