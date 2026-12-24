#!/usr/bin/env python3
"""decay.py CENTRE.json ...: how the centre's scaled coefficients fall in the harmonic |mu| and in the power j (l1 sums of moduli)."""
import json
import sys

import numpy as np

for path in sys.argv[1:]:
    d = json.load(open(path))
    J = max(r[0] for r in d["Y"]); M = max(abs(r[1]) for r in d["Y"]); A = np.zeros((J + 1, 2 * M + 1))
    for r in d["Y"]:
        A[r[0], r[1] + M] = abs(complex(r[2] + r[4], r[3] + r[5]))
    mu = np.abs(np.arange(-M, M + 1)); tot = A.sum()
    print(f"{path.split('/')[-1].split(chr(92))[-1]}: rho {d['rho']}, powers 0..{J}, |mu| <= {M}, omega {d['omega'][:18]}, l1 of Y {tot:.4g}")
    print("  share of the l1 norm in the harmonics |mu| > m:")
    for m in (11, 21, 31, 41, 45, 51, 61, 71, 81):
        if m < M:
            print(f"    m = {m:3d}: {A[:, mu > m].sum() / tot:.2e}")
    col = [A[:, mu == m].sum() for m in range(1, M + 1, 2)]
    ms = [m for m, c in zip(range(1, M + 1, 2), col) if c / tot > 1e-25]
    a, b = ms[len(ms) // 3], ms[-1]
    rate = (col[(b - 1) // 2] / col[(a - 1) // 2]) ** (2 / (b - a))
    print(f"  harmonic sum falls by {rate:.4f} per step of 2 (mu {a} to {b})")
    for tol in (1e-8, 1e-10, 1e-12):
        m = next((m for m in range(1, M, 2) if A[:, mu > m].sum() / tot < tol), None)
        print(f"  share beyond |mu| below {tol:.0e} from m = {m}")
    row = A.sum(1)
    print("  share of the l1 norm in the powers j > n: " + ", ".join(f"n={n}: {row[n + 1:].sum() / tot:.1e}" for n in (10, 20, 30, 40, 50, 60, 80) if n < J))
    for tol in (1e-8, 1e-10, 1e-12):
        n = next((n for n in range(J) if row[n + 1:].sum() / tot < tol), None)
        print(f"  share beyond power below {tol:.0e} from n = {n}")
