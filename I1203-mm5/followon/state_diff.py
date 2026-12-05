#!/usr/bin/env python3
"""max |z_new - z_old| of two saved states, high and low parts apart and summed after the difference (a sum zh + zl in f64 loses the low part).

    ~/venv-i1157/bin/python -I state_diff.py OLD.npz NEW.npz        (needs the code repo's hp on sys.path: set HP)"""
import os
import sys

sys.path.insert(0, os.path.expanduser(os.environ.get("HP", "~/Source/choptuik-i1203/hp")))
import numpy as np  # noqa: E402

import tau_map_gain as T  # noqa: E402

h0, l0, m0 = T.load_state(sys.argv[1])
h1, l1, m1 = T.load_state(sys.argv[2])
dh, dl = np.asarray(h1) - np.asarray(h0), np.asarray(l1) - np.asarray(l0)
d = np.abs(dh + dl)
i = int(np.argmax(d))
print(f"n {len(dh)}; max|dz_hi| {np.abs(dh).max():.3e}, max|dz_lo| {np.abs(dl).max():.3e}, max|dz_hi + dz_lo| {d.max():.3e} at index {i} of {len(dh)}; "
      f"|z| there {abs(h0[i]):.3e}; relative {d.max() / max(abs(h0[i]), 1e-300):.3e}; Delta change {float(dh[-1] + dl[-1]):+.3e}")
