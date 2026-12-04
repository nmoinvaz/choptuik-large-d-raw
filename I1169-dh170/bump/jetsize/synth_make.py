"""Planted-truth data for jet_size.py: jets_new.npz-like and jets_old.npz-like files with a known answer.

    python -I synth_make.py <outdir>      (numpy; writes synth_new.npz and synth_old.npz)

od is a random eight-part jet; new's qd and dd jets are its first four and two parts (exact to qd), old's qd jet has part 3
moved by up to 2^-210 |x| at M 32 and part 2 by up to 2^-160 |x| at M 48. jet_size.py must read new at ~0 against od,
old at 3.8 u s_k at M 32 (the planted 4 u), M 48's change 2^50 times M 32's, and the dd jets BAD.
"""
import sys

import numpy as np


def make(tag):
    rng = np.random.default_rng(1)
    d = {}
    for M in (32, 48):
        for n in (8, 20):
            N = 25
            base = rng.uniform(-1, 1, (n, 1, N)) * 10.0 ** rng.integers(-3, 1, (n, 1, N))
            parts = np.concatenate([base * (2.0 ** (-60 * p)) * (rng.uniform(0.5, 1, (n, 1, N)) if p else 1) for p in range(8)], axis=1)
            qd, dd = parts[:, :4, :].copy(), parts[:, :2, :].copy()
            if tag == "old":
                qd[:, 3, :] += np.abs(base[:, 0, :]) * 2.0 ** -210 * rng.uniform(0, 1, (n, N)) * (M == 32)
                qd[:, 2, :] += np.abs(base[:, 0, :]) * 2.0 ** -160 * rng.uniform(0, 1, (n, N)) * (M == 48)
            else:
                rng.uniform(0, 1, (n, N))
                rng.uniform(0, 1, (n, N))
            d[f"od_{M}_{n}"], d[f"qd_{M}_{n}"], d[f"dd_{M}_{n}"] = parts, qd, dd
    return d


for tag in ("new", "old"):
    np.savez(f"{sys.argv[1]}/synth_{tag}.npz", hpkernel=np.array("synthetic"), **make(tag))
