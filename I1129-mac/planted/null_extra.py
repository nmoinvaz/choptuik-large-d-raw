"""#1129: reported, not judged, for the null-vector post: per run, Delta's share in the near-null subspace (|V[Delta, :d]|^2),
the relative residual of one run's subspace outside another's (p1, c0, m_h, Delta rows), the node's cos(p, m) per null vector
(min, median, max), and the left vectors' cosines cos(u_cp, u_hp), cos(u_cm, u_hm) (median).
    null_extra.py A.npz [B.npz ...]"""
import sys
import numpy as np
fs = sys.argv[1:]
Z = {f: np.load(f) for f in fs}
for f, z in Z.items():
    d, M, V, U = int(z["d"]), int(z["M"]), z["V"], z["U"]
    o = 2 * M
    c = lambda a, b: float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))  # noqa: E731
    cpm = np.array([c(V[o:o + M, i], V[o + M:o + 2 * M, i]) for i in range(d)])
    ch = np.array([c(U[0:M, i], U[3 * M:4 * M, i]) for i in range(d)])
    cm = np.array([c(U[M:2 * M, i], U[4 * M:5 * M, i]) for i in range(d)])
    print(f"{f}: d {d}, kfreeze {int(z['kfreeze'])}; |V[Delta,:d]|^2 {float((V[-1, :d] ** 2).sum()):.6f}; node cos(p,m) min "
          f"{cpm.min():+.4f} median {np.median(cpm):+.4f} max {cpm.max():+.4f}; cos(u_cp,u_hp) median {np.median(ch):+.4f}, "
          f"cos(u_cm,u_hm) median {np.median(cm):+.4f}")
for i, a in enumerate(fs):
    for b in fs[i + 1:]:
        za, zb = Z[a], Z[b]
        M = int(za["M"])
        if int(za["d"]) != int(zb["d"]):
            continue
        idx = np.r_[0:2 * M, 5 * M:6 * M + 1]
        Qa = np.linalg.qr(za["V"][idx, :int(za["d"])])[0]
        B = zb["V"][idx, :int(zb["d"])]
        print(f"{b} outside span({a}) on p1, c0, m_h, Delta: relative residual "
              f"{np.linalg.norm(B - Qa @ (Qa.T @ B)) / np.linalg.norm(B):.2e}")
