"""Smallest singular values of K = [G_20 | -B_h] on the low-harmonic subspaces (an upper bound on sigma_min of hp's Jacobian):
Usage: angle.py CHAIN_PREFIX HOR_PREFIX"""
import sys, json
import numpy as np
sys.path.insert(0, "/home/sprite/out1217")
import lib1217 as L, march as Mr
cp, hp_ = sys.argv[1], sys.argv[2]
Z = np.load(cp + ".npz"); H = np.load(hp_ + ".npz")
nodes = sorted(int(k[1:]) for k in Z.files if k.startswith("G"))
G = Z[f"G{nodes[-1]}"]                   # (dc, 4, Np) at node 20
Vc = Z["V"]; M = Vc.shape[0] // 2
Np = G.shape[-1]
B = Mr.trunc(H["B"], Np)                 # (dh, 4, Np)
Vh = H["V"]
w = np.sqrt(M / Np)
dc, dh = G.shape[0], B.shape[0]
Gm = (w * G.reshape(dc, -1)).T
Bm = (w * B.reshape(dh, -1)).T
Kmat = np.concatenate([Gm, -Bm], axis=1)
U, s, Vt = np.linalg.svd(Kmat, full_matrices=False)
print(f"{cp} + {hp_}: dc {dc} dh {dh} Np {Np}; K is {Kmat.shape}")
print("smallest singular values of K:", " ".join(f"{x:.3e}" for x in s[-8:][::-1]), "| largest", f"{s[0]:.2e}")
print("sigma_min of G_20 alone", f"{np.linalg.svd(Gm, compute_uv=False)[-1]:.3e}", " of B_h alone", f"{np.linalg.svd(Bm, compute_uv=False)[-1]:.3e}")
for j in (1, 2):
    v = Vt[-j]
    vc = Vc @ v[:dc]; vh = Vh @ v[dc:]
    nc, nh = np.linalg.norm(v[:dc]), np.linalg.norm(v[dc:])
    h1 = L.significant(L.harmonics(vc[:M], "odd"), 2e-3 * max(1e-300, np.abs(vc).max())) if nc > 0 else {}
    h2 = L.significant(L.harmonics(vc[M:], "even"), 2e-3 * max(1e-300, np.abs(vc).max()))
    print(f"vector {j} (sigma {s[-j]:.3e}): |v_c| {nc:.3f} |v_h| {nh:.3f}; centre content: " +
          ", ".join(f"p1 k{k} {c}" if True else "" for (k, c) in sorted(h1)[:12]) + " | " + ", ".join(f"c0 k{k} {c}" for (k, c) in sorted(h2)[:12]))
np.save(cp + "_Ks.npy", s)
