#!/usr/bin/env python3
"""p1's odd harmonics 1 to 15 of form-S states, with phases:  p1_harm.py HPDIR S.npz [...]"""
import sys

sys.path.insert(0, sys.argv[1])
import numpy as np
from octo_corrector import load_o

for f in sys.argv[2:]:
    z, m = load_o(f)
    M = int(m["M"])
    p = sum(np.asarray(z[q])[:M] for q in range(7, -1, -1))
    c = [np.dot(p, np.exp(-1j * np.pi * np.arange(M) * k / M)) * 2 / M for k in range(1, 16, 2)]
    print(f"D {m['D_str'][:6]:6s} {f.split('third/')[1][:44]:44s}", " ".join(f"{abs(v):.2e}/{np.angle(v):+.2f}" for v in c))
