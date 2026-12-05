"""Read a chain_*.npz (columns' images G_b at the nodes): singular values per node, the minimizing centre vector, its mass per node and harmonic content.
Usage: analyze_chain.py PREFIX [NODE_END]"""
import sys, json
import numpy as np
sys.path.insert(0, "/home/sprite/out1217")
import lib1217 as L

pre = sys.argv[1]
Z = np.load(pre + ".npz")
rec = json.load(open(pre + ".json")) if len(sys.argv) < 3 else None
M, d, Np = (int(x) for x in (None,) * 0) if False else (None, None, None)
nodes = sorted(int(k[1:]) for k in Z.files if k.startswith("G"))
V = Z["V"]
d = V.shape[1]; M = V.shape[0] // 2
first = Z[f"G{nodes[0]}"]
Np = first.shape[-1]
w = np.sqrt(M / Np)
labels = json.load(open(pre + ".json"))["labels"] if True else None
out = []
Gm = {b: (w * Z[f"G{b}"].reshape(d, -1)).T for b in nodes}       # (4Np, d)
for b in nodes:
    sv = np.linalg.svd(Gm[b], compute_uv=False)
    out.append((b, sv))
print(f"{pre}: d={d}, Np={Np}")
print("node  x-index  sigma_min      sigma_2        sigma_3 ... sigma_max")
for b, sv in out:
    print(f"{b:3d}  {sv[-1]:.3e}  {sv[-2]:.3e}  {sv[-3]:.3e}  ... {sv[0]:.3e}")
bend = nodes[-1]
U, s, Vt = np.linalg.svd(Gm[bend], full_matrices=False)
vmin = Vt[-1]            # coefficient vector over the d columns, minimizing ||G v|| at the last node
print(f"\nminimizing centre vector at node {bend}: sigma {s[-1]:.3e}; its mass per node (|v_b|^2 / |v_c|^2) and coefficients:")
vc = V @ vmin
vc_norm2 = float(vc @ vc)
for b in nodes:
    nb = np.linalg.norm(Gm[b] @ vmin) ** 2
    print(f"  node {b:2d}: {nb / vc_norm2:.3e}", end="")
    if b % 4 == 3: print()
print()
h1 = L.harmonics(vc[:M], "odd"); h2 = L.harmonics(vc[M:], "even")
sig = {("p1",) + k: v for k, v in L.significant(h1, 1e-6).items()}
sig.update({("c0",) + k: v for k, v in L.significant(h2, 1e-6).items()})
print("harmonic content of the minimizing vector (weight):", {k: round(v, 4) for k, v in sig.items()})
