#!/usr/bin/env python3
"""The step between two form-S states by harmonic: max over the fields of |harmonic k of (B - A)|, and the field where it is.
    step_h.py HPDIR A.npz B.npz"""
import sys

sys.path.insert(0, sys.argv[1])
import numpy as np
from form_s import groups_s
from octo_corrector import load_o

(za, m), (zb, _) = load_o(sys.argv[2]), load_o(sys.argv[3])
M, K = int(m["M"]), len(m["nodes"])
d = sum(np.asarray(zb[q]) - np.asarray(za[q]) for q in range(7, -1, -1))
a = np.asarray(za[0])


def harm(v, k):
    return abs(np.dot(v, np.exp(-1j * np.pi * np.arange(M) * k / M))) * (1 if k == 0 else 2) / M


print(f"D {m['D_str']}: first harmonic of A's p1 times sqrt(D - 2) {harm(a[:M], 1) * np.sqrt(float(m['D_str']) - 2):.10f}")
print(f"step in Delta {d[-1]:+.3e}\n| k | step's largest harmonic k | in field | p1's harmonic k of A |\n| --- | --- | --- | --- |")
for k in range(16):
    odd = k % 2 == 1
    v = {n: harm(d[s], k) for n, s in groups_s(M, K).items() if (n in ("p1", "mh") or n[-1] in "pm") == odd}
    top = max(v, key=v.get)
    print(f"| {k} | {v[top]:.2e} | {top} | {harm(a[:M], k) if odd else float('nan'):.2e} |")
