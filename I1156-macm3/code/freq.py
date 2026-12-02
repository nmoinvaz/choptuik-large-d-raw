#!/usr/bin/env python3
"""#1156: the dominant angular frequency of d chi(0)/dt in a time window, from vac_run.py's _central.npy files.

    python3 freq.py T0 T1 FILE_central.npy [...]

Per file: the samples in [T0, T1] (uniform, every 1e-4), d chi(0)/dt by differences, its FFT after removing the mean,
and the frequency of the largest peak with its share of the power; also the window's max |d chi/dt|.
"""
import sys

import numpy as np

t0, t1 = float(sys.argv[1]), float(sys.argv[2])
for f in sys.argv[3:]:
    c = np.load(f)
    t, x = c[:, 0], c[:, 1]
    m = (t >= t0) & (t <= t1)
    t, x = t[m], x[m]
    dt = np.median(np.diff(t))
    v = np.diff(x) / np.diff(t)
    v = v - v.mean()
    P = np.abs(np.fft.rfft(v * np.hanning(v.size))) ** 2
    w = 2 * np.pi * np.fft.rfftfreq(v.size, dt)
    k = int(np.argmax(P[1:])) + 1
    print(f"{f.split('/')[-1]}: dt {dt:.2e}, omega_peak {w[k]:.1f} (Nyquist {np.pi / dt:.0f}), power share "
          f"{P[k] / P.sum():.2f}, max|dchi/dt| {np.abs(np.diff(x) / np.diff(t)).max():.3e}")
