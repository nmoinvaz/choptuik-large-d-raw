"""the differences of the solved states, in the scaled unknowns on the shared nodes: ratio of each to the one before"""
import sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import numpy as np
from ladder_8up_c import shared
from octo_corrector import load_o
F = {3: "s3r/D74", 4: "s4k9/D74", 5: "s5k9/D74", 6: "s6k/D74_h11", 7: "s7_own/D74b_x500"}
nodes = [0.15, 0.3, 0.4, 0.5, 0.6, 0.7]
for n, f in F.items():
    z, m = load_o(f"states/{f}.npz")
    print(n, f, "nodes", m["nodes"], "Delta", f"{float(sum(v[-1] for v in z[::-1])):.9f}")
lists = [load_o(f"states/{f}.npz")[1]["nodes"] for f in F.values()]
nodes = [x for x in lists[0] if all(any(abs(x - y) < 1e-12 for y in o) for o in lists)]
Z = {n: shared(f"states/{f}.npz", nodes)[0] for n, f in F.items()}
d = {n: Z[n] - Z[n - 1] for n in (4, 5, 6, 7)}
for n in (5, 6, 7):
    a, b = d[n][:-1], d[n - 1][:-1]
    rho = a @ b / (b @ b)
    print(f"d{n} = {rho:.4f} d{n - 1}, left over {np.linalg.norm(a - rho * b) / np.linalg.norm(a):.3e}; Delta's ratio {d[n][-1] / d[n - 1][-1]:.4f}; |d{n}|/|z| {np.linalg.norm(a) / np.linalg.norm(Z[n]):.2e}")
for n in (6, 7):
    A = np.column_stack([d[n - 1][:-1], d[n - 2][:-1]])
    c = np.linalg.lstsq(A, d[n][:-1], rcond=None)[0]
    print(f"d{n} = {c[0]:.4f} d{n - 1} {c[1]:+.4f} d{n - 2}, left over {np.linalg.norm(d[n][:-1] - A @ c) / np.linalg.norm(d[n][:-1]):.3e}")
