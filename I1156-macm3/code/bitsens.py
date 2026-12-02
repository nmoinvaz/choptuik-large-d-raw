#!/usr/bin/env python3
"""#1156: is a run's late central signal deterministic (truncation) or bit-sensitive (rounding)?

    python3 bitsens.py T0 RUN_A_central.npy A_A RUN_B_central.npy A_B

Two vac_run.py runs on the same grid whose amplitudes differ by a tiny relative amount (A_B = A_A (1 + delta)). Their
central histories, each divided by its own A, agree to about delta where the evolution is deterministic in the data
(truncation error is), and differ at the size of the signal itself where it is seeded by rounding, whose bits the change
of A reshuffles. Prints, for t >= T0, max |d chi_A/dt / A_A - d chi_B/dt / A_B| relative to max |d chi_A/dt / A_A|, and
the same for t < T0 (the physical pulse) as the reference. Exit 0 always (a report).
"""
import sys

import numpy as np

t0 = float(sys.argv[1])
a = np.load(sys.argv[2]); A_a = float(sys.argv[3])
b = np.load(sys.argv[4]); A_b = float(sys.argv[5])
assert a.shape == b.shape and np.array_equal(a[:, 0], b[:, 0]), "different time grids"
t = a[:-1, 0]
va = np.diff(a[:, 1]) / np.diff(a[:, 0]) / A_a
vb = np.diff(b[:, 1]) / np.diff(b[:, 0]) / A_b
for name, m in (("t <  T0", t < t0), ("t >= T0", t >= t0)):
    d = np.abs(va[m] - vb[m]).max()
    s = np.abs(va[m]).max()
    print(f"{name}: max |g_A - g_B| / max |g_A| = {d / s:.3e} (max |g_A| {s:.3e})")
