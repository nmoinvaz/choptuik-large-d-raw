"""move_start.py STATE OUT: Delta moved by +1e-10, every other unknown left. (Random +-1e-10 on every sample, the first
try, is in D360_moved_noise/: noise in the top harmonics, |F| 1.17e9, and no release step was accepted.)"""
import sys

import numpy as np

from octo_corrector import delta_digits, load_o, save_o

z8, meta = load_o(sys.argv[1])
u = np.array(z8[0], dtype=float)
u[-1] += 1e-10
z = [np.ascontiguousarray(u)] + [np.ascontiguousarray(q) for q in z8[1:]]
save_o(sys.argv[2], z, meta)
print(f"moved Delta by 1e-10: {delta_digits(z8, 40)} -> {delta_digits(z, 40)}")
