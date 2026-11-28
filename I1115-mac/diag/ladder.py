#!/usr/bin/env python3
"""#1115 design-note diagnostics on cached float64 blocks (ell_orth.py BlockCache files, block 12 'fast').

    python ladder.py CACHE_DIR_C55 CACHE_DIR_C31 WORKTREE_SOLVER_MATTER

(1) centre map G's singular values (Godunov sweep, s/s_0) for the kappa series K70, K50, K35, chord-all, K25 at
    k_c 55, D 16, lam 2.244795: is the decay of the decaying directions kappa-dependent (RK dissipation)?
(2) A = [-Q_G, Q_H] at node 11: the 12 smallest singular values at three lam and five states (lam-, state-,
    kappa-dependence of the ladder);
(3) per centre column (q harmonic k, Re part): its image norm at node 11 over the largest column image, and its
    residual outside span(H) (is any single harmonic near-regular at the horizon?);
(4) G's singular values with G's columns normalized (an equilibration of the centre data);
k_c 31, D 10.5 (lam 2.873) beside k_c 55 in (3) and (4)."""
import sys
import numpy as np

C55, C31, SM = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, SM)
import ell_orth as eo


def ld(fn):
    d = np.load(fn)
    return [d[f"arr_{i}"] for i in range(13)], int(d["steps"]), float(d["F"])


L0 = "2.244795"
LAMS = ["2.2435265864322287", "2.244795", "2.2469734135677712"]
TAGS = ("k070", "k050", "k35", "all", "k025")
print("(1) centre map singular values, log10 s/s0, every 6th of 111 (k_c 55, D 16, lam 2.244795)")
for t in TAGS:
    B, steps, F = ld(f"{C55}/{t}_fast_lam{L0}.npz")
    s = np.linalg.svd(eo.centre_map(B)[1], compute_uv=False)
    print(f"  {t:5s} steps {steps:5d} |F| {F:.2e}:", " ".join(f"{v:.2f}" for v in np.log10(s[::6] / s[0])))
print("(2) A = [-Q_G, Q_H]: 12 smallest singular values, log10")
for t in TAGS:
    for lam in LAMS:
        B, _, _ = ld(f"{C55}/{t}_fast_lam{lam}.npz")
        Q = eo.centre_map(B)[0]
        sv = np.linalg.svd(np.hstack([-Q, eo.qrp(B[12])[0]]), compute_uv=False)
        print(f"  {t:5s} lam {float(lam):.6f}:", " ".join(f"{v:.2f}" for v in np.log10(sv[-12:])))


def percol(fn, kc):
    B, _, _ = ld(fn)
    G = B[0]
    for i in range(1, 12):
        G = B[i] @ G
    QH = eo.qrp(B[12])[0]
    nh = len(np.arange(1, kc + 1, 2))
    gmax = np.linalg.norm(G, axis=0).max()
    print(f"(3) k_c {kc}: {fn.split('/')[-1]}")
    rr = []
    for h in range(nh):
        g = G[:, h]
        n = np.linalg.norm(g)
        r = np.linalg.norm(g - QH @ (QH.T @ g)) / n
        rr.append(r)
        if h % 3 == 0 or h == nh - 1:
            print(f"  q harmonic {2 * h + 1:3d}: |image|/max {n / gmax:.1e}, residual outside span(H) {r:.2f}")
    allr = [np.linalg.norm(G[:, j] - QH @ (QH.T @ G[:, j])) / np.linalg.norm(G[:, j]) for j in range(G.shape[1])]
    print(f"  every centre column: residual outside span(H) min {min(allr):.2f}, max {max(allr):.2f}")
    Q, T, _ = eo.centre_map(B)
    s = np.linalg.svd(T, compute_uv=False)
    cn = np.linalg.norm(T, axis=0)
    se = np.linalg.svd(T / cn, compute_uv=False)
    print(f"(4) k_c {kc}: G sv log10, every 8th      :", " ".join(f"{v:.1f}" for v in np.log10(s[::8] / s[0])))
    print(f"    k_c {kc}: columns normalized, every 8th:", " ".join(f"{v:.1f}" for v in np.log10(se[::8] / se[0])),
          f"(column norms span {np.log10(cn.min() / cn.max()):.2f} decades)")


percol(f"{C55}/k35_fast_lam{L0}.npz", 55)
percol(f"{C31}/kc31_fast_lam2.873.npz", 31)
