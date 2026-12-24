"""quotients of neighboring ratios of p1's harmonics, r7/r5 r9/r7 r11/r9 r13/r11, per state file"""
import sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import json, numpy as np
from octo_corrector import load_o
th = np.pi * np.arange(32) / 32
for spec in sys.argv[1:]:
    name, p = spec.split("=", 1)
    z, m = load_o(p)
    p1 = sum(np.asarray(q) for q in z[::-1])[:32]
    c = {n: complex(p1 @ np.cos(n * th), p1 @ np.sin(n * th)) for n in range(1, 14, 2)}
    r = {n: c[n] / c[n - 2] for n in range(3, 14, 2)}
    print(f"{name:8s} kf {m.get('kfreeze', '?')}: " + "  ".join(f"q{n} {(r[n] / r[n - 2]).real:.4f}{(r[n] / r[n - 2]).imag:+.4f}i" for n in (7, 9, 11, 13)))
