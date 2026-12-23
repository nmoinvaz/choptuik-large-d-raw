"""move_start.py STATE OUT: every unknown after p1 moved by +-1e-10 (random signs, seed 1) and Delta by +1e-10.
p1 is left alone: release_ls reads the held harmonics' values from it."""
import sys

import numpy as np

from octo_corrector import delta_digits, load_o, save_o

z8, meta = load_o(sys.argv[1])
M = int(meta["M"])
u = np.array(z8[0], dtype=float)
sign = np.random.default_rng(1).choice([-1.0, 1.0], size=len(u) - M)
sign[-1] = 1.0
u[M:] += 1e-10 * sign
z = [np.ascontiguousarray(u)] + [np.ascontiguousarray(q) for q in z8[1:]]
save_o(sys.argv[2], z, meta)
print(f"moved {len(u) - M} of {len(u)} unknowns by 1e-10; Delta {delta_digits(z8, 40)} -> {delta_digits(z, 40)}")
