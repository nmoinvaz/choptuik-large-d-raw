"""Overlap of the weak vectors of two weak_dir runs on the same chart and M (their _X.npz files, columns = x_j, by sigma).
    python k10_overlap.py A_X.npz B_X.npz OUT.json [--n 4] [--mutate]
Reports |<x_i(A), x_j(B)>| for i, j < n (columns normalized), and the singular values of the 2- and 4-column cross Gram
(cosines of the principal angles between the weakest subspaces).
Controls: (i) A against itself gives 1 on the diagonal to 1e-12; (ii) a random unit vector against x_1(A) gives below 0.05
(its expectation is 1/sqrt(n_unknowns)). --mutate rolls one copy of A by one entry in control (i): it must fail, exit 1."""
import json
import sys

import numpy as np

a, b, out = sys.argv[1:4]
n = int(sys.argv[sys.argv.index("--n") + 1]) if "--n" in sys.argv else 4
mut = "--mutate" in sys.argv


def load(p):
    X = np.load(p)["X"][:, :n].astype(float)
    return X / np.linalg.norm(X, axis=0)


A, B = load(a), load(b)
G = np.abs(A.T @ B)
sv = {str(k): np.linalg.svd(A[:, :k].T @ B[:, :k], compute_uv=False).tolist() for k in (2, 4) if k <= n}
A2 = np.roll(A, 1, axis=0) if mut else A
self_dev = float(np.abs(np.diag(np.abs(A.T @ A2)) - 1).max())
r = np.random.default_rng(1).standard_normal(A.shape[0])
r /= np.linalg.norm(r)
rand = float(abs(A[:, 0] @ r))
ok = {"self_is_1": self_dev < 1e-12, "random_small": rand < 0.05}
res = {"A": a, "B": b, "abs_gram": G.tolist(), "principal_cosines": sv, "x1_x1": float(G[0, 0]),
       "self_dev": self_dev, "random_overlap": rand, "controls": ok}
json.dump(res, open(out, "w"), indent=1)
np.set_printoptions(precision=4, suppress=True)
print("|<x_i(A), x_j(B)>|:\n", G)
print("principal cosines:", sv)
print("x1.x1 %.4f; self dev %.2e; random %.2e; controls %s" % (G[0, 0], self_dev, rand, ok))
sys.exit(0 if all(ok.values()) else 1)
