#!/usr/bin/env python3
"""#1153 probe 5: the x chart's own tau truncation at each node, to read probe 2's chart difference against.

    python3 p5_mdiff.py STATE_M320.npz STATE_M384.npz OUT.csv [--mutate]

The stored D 3.04315 states at M 320 and M 384 (raw I945-win2/leg/states): at every node common to both, the M 320
fields (p, m odd, a, c even, extended from the half grid to the full 2M grid) are Fourier-interpolated to the M 384
grid, and the largest difference is taken relative to each field's largest value. Writes OUT.csv (x, rel_p, rel_m,
rel_a, rel_c) and prints Delta at both M. Check (exit 1 on failure): at the nodes x >= 0.05, every difference is below
1e-4, so the interpolation lines the two grids up. --mutate shifts the M 320 grid by one point; the check must fail.
"""
import csv
import sys

import numpy as np

from hpkernel.driver import load


def nodes_of(path):
    zh, zl, meta = load(path)
    z = np.asarray(zh) + np.asarray(zl)
    M = meta["M"]
    out = {}
    for i, x in enumerate(meta["nodes"]):
        o = 2 * M + 4 * M * i
        p, m, a, c = z[o:o + 4 * M].reshape(4, M)
        out[round(x, 12)] = (np.concatenate([p, -p]), np.concatenate([m, -m]), np.concatenate([a, a]),
                             np.concatenate([c, c]))
    return M, out, float(z[-1])


def interp(f, n2):
    n = len(f)
    F = np.fft.fft(f) / n
    G = np.zeros(n2, complex)
    h = n // 2
    G[:h] = F[:h]
    G[-h + 1:] = F[-h + 1:]
    G[h] = F[h] / 2  # the Nyquist term split between +h and -h
    G[-h] = F[h] / 2
    return np.real(np.fft.ifft(G) * n2)


M1, n1, d1 = nodes_of(sys.argv[1])
M2, n2, d2 = nodes_of(sys.argv[2])
mutate = "--mutate" in sys.argv
if mutate:
    n1 = {x: tuple(np.roll(f, 1) for f in v) for x, v in n1.items()}
print(f"Delta M {M1} {d1:.15f}, M {M2} {d2:.15f}, difference {d2 - d1:+.3e}")
rows = []
for x in sorted(set(n1) & set(n2)):
    r = [np.abs(interp(f1, 2 * M2) - f2).max() / np.abs(f2).max() for f1, f2 in zip(n1[x], n2[x])]
    rows.append(dict(x=x, rel_p=f"{r[0]:.2e}", rel_m=f"{r[1]:.2e}", rel_a=f"{r[2]:.2e}", rel_c=f"{r[3]:.2e}"))
    print(rows[-1])
with open(sys.argv[3], "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
far = max(float(r[k]) for r in rows if r["x"] >= 0.05 for k in ("rel_p", "rel_m", "rel_a", "rel_c"))
ok = far < 1e-4
print(f"largest difference at x >= 0.05: {far:.2e} ({'< 1e-4 PASS' if ok else '>= 1e-4 FAIL'})", "(mutated)" if mutate else "")
sys.exit(0 if ok else 1)
