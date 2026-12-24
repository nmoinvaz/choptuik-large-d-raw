"""ds/dt at the kf 11 stage's first point, by slope()'s stop and by t5's: slope_measure.py STATE D KF KS THREADS
(PYTHONPATH=hp of wip/i1326-highladder; ladder_reduce.py unchanged, the loop below is slope()'s with both stops recorded)"""
import sys

import numpy as np

from ladder_reduce import C, Reduced, approach, exact_dot, setup
from ladder_solve import held_field
from octo_corrector import load_o
from multidouble import DDLu, qd_axpy


def trace(r, z, n_max=20):
    L, k, h = r.L, r.k, 2.0 ** -93
    lu, Vw = DDLu(*r.border(z)), (r.w[:, None] * r.V).T
    o, E = np.zeros(L), np.zeros((L + k, k))
    E[L:] = np.eye(k)
    X, R = [np.zeros((L + k, k)) for _ in range(4)], (E, 0 * E)
    out = []
    for n in range(n_max):
        d = [np.asarray(q) for q in lu.solve(C(R[0]), C(R[1]))]
        X = [np.asarray(q).reshape(L + k, k) for q in qd_axpy(1.0, C(d[0].ravel()), C(d[1].ravel()), np.zeros(d[0].size), np.zeros(d[0].size),
                                                              *[C(q.ravel()) for q in X])]
        S, e = X[0][L:].copy(), d[0][L:].copy()
        row = np.abs(S).max(axis=1)[:, None]
        out.append((S, np.abs(e).max(), np.abs(np.linalg.solve(S / row, e / row)).max()))
        print(f"  refinement {n}: correction {out[-1][1]:.1e}, |S^-1 e| {out[-1][2]:.1e}", flush=True)
        if out[-1][1] <= 1e-4 / r.gv.max() and n and out[-1][2] <= 1e-3:
            break
        R = np.zeros((L + k, k)), np.zeros((L + k, k))
        for j in range(k):
            v = [C(q[:L, j]) for q in X]
            f = qd_axpy(-1.0, *r.c.F([C(np.asarray(q)) for q in qd_axpy(-h, *v, *z)]), *r.c.F([C(np.asarray(q)) for q in qd_axpy(h, *v, *z)]))
            p = [np.asarray(q) * (-0.5 / h) for q in f]
            for i in range(k):
                for q in X:
                    p = qd_axpy(-float(q[L + i, j]), C(r.U[:, i]), o, o, o, *[C(np.asarray(a)) for a in p])
            R[0][:L, j], R[1][:L, j] = np.asarray(p[0]), np.asarray(p[1])
            R[0][L:, j] = [exact_dot(E[L + i, j], -Vw[i], [q[:L, j] for q in X]) for i in range(k)]
    return out


def main():
    path, D, kf, ks, thr = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    z8, meta = load_o(path)
    z = [C(np.array(q)) for q in z8[:4]]
    h = held_field(list(z) + [np.zeros(len(z[0]))] * 4, int(meta["M"]), tuple(range(kf + 2, 14, 2)))[:4]
    c = setup(meta, D, kf, ks, thr, z[0])
    z, nF, ok = approach(c, z, h, kf + 1, 1e-10, False)
    c = setup(meta, D, kf, ks, thr, z[0])
    r = Reduced(c, z, h, kf + 1, "none", False)
    z, s, S_at, it, nF = r.at(z, (np.zeros(r.k), np.zeros(r.k)), np.zeros(r.k), min(1e-31, 1e-13 / float(r.gv.max())))
    print(f"kf {kf}: |F| {nF:.1e}, |s| {np.abs(s[0]).max():.1e}, gv.max {r.gv.max():.1e}, stop 1e-4/gv.max {1e-4 / r.gv.max():.1e}")
    got = trace(r, z)
    old = next((i for i, (S, a, b) in enumerate(got) if a <= 1e-4 / r.gv.max()), None)
    new = next((i for i, (S, a, b) in enumerate(got) if i and b <= 1e-3), None)
    print(f"old stop at refinement {old} (equals slope(): {old is not None and np.array_equal(got[old][0], S_at)}), new stop at {new}")
    last = got[-1][0]
    for name, a, b in (("old", old, new), ("old", old, len(got) - 1), ("new", new, len(got) - 1)):
        if a is None or b is None:
            continue
        row = np.abs(got[b][0]).max(axis=1)[:, None]
        A, B = got[a][0] / row, got[b][0] / row
        print(f"max |S_{name}^-1 S_{b} - 1| ({name} = refinement {a}): {np.abs(np.linalg.solve(A, B) - np.eye(len(A))).max():.2e}")
    row = np.abs(last).max(axis=1)[:, None]
    sv = np.linalg.svd(last / row, compute_uv=False)
    print(f"row-scaled S, last refinement: singular values {sv[0]:.1e} to {sv[-1]:.1e}")


main()
