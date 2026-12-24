#!/usr/bin/env python3
"""explore2.py CENTRE J M T MUL [T MUL ...]: the errors of the eigenvalues 0, 1, 2 and the count at Re >= -0.1, with the fields' products by
fftconvolve (MUL fft) or by row-wise direct convolution (MUL direct). A scratch diagnostic."""
import sys
import time

import numpy as np

args = sys.argv[1:]
sys.argv = [sys.argv[0]]
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361ms345/solver/inner_conv")
import mode_second as ms

fft = ms.mul2


def direct(a, b):
    out = np.zeros_like(a); ja = [j for j in range(len(a)) if a[j].any()]; jb = [j for j in range(len(b)) if b[j].any()]
    for i in ja:
        for j in jb:
            if i + j <= ms.JF:
                out[i + j] += np.convolve(a[i], b[j])[ms.MF:3 * ms.MF + 1]
    return out


path, J, M = args[0], int(args[1]), int(args[2]); raw = ms.load(path); made = {}
for T, how in zip(args[3::2], args[4::2]):
    t0 = time.time()
    if how not in made:
        ms.mul2 = fft if how == "fft" else direct; made[how] = ms.fields(*raw)
    F = made[how]; L, jr, mu = ms.hill(ms.lam_nu(F, J, 2 * M + 4), F["om"], J, M); Ls, s = ms.scaling(L, J, M, F["rho"]); del L
    d = float(T) ** np.tile(np.repeat(np.arange(J + 1), M + 1), 2); Ls *= d[None, :]; Ls /= d[:, None]
    ev = np.linalg.eigvals(Ls); se = ms.strip_eigs(ev, F["om"], -0.1); err = [np.abs(se - z).min() for z in (0, 1, 2)]
    above = se[se.real >= -0.1]
    print(f"T {T} {how}: errors " + " ".join(f"{e:.1e}" for e in err) + f", count {len(above)}  {time.time() - t0:.0f} s: " + " ".join(f"{z.real:+.4f}{z.imag:+.4f}i" for z in above if z.imag >= -1e-3), flush=True)
