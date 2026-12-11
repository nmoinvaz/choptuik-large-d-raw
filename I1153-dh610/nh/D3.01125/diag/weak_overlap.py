#!/usr/bin/env python3
"""#1153: principal angles between the weak spans of two jac_diag outputs.

    python3 -I weak_overlap.py A_weak.npz B_weak.npz [--k 8]
    python3 -I weak_overlap.py --selftest [--mutate=scramble|zero]

Each file holds sigma (n,) and X (N, n), the weak right singular directions as columns. Prints the cosines of the principal
angles between the first k columns of each (QR, then the singular values of Qa^T Qb), and for each column of A its largest
cosine with the span of B's columns. --selftest checks identical spans (all cosines 1), an orthogonal pair (all 0) and a
planted rotation by a known angle; --mutate=scramble permutes the rows of B and --mutate=zero zeroes its first direction: each
makes it fail (exit 1).
"""
import sys

import numpy as np


def cosines(Xa, Xb):
    qa, _ = np.linalg.qr(Xa)
    qb, _ = np.linalg.qr(Xb)
    return np.linalg.svd(qa.T @ qb, compute_uv=False)


def per_column(Xa, Xb):
    qb, _ = np.linalg.qr(Xb)
    return [float(np.linalg.norm(qb.T @ (x / np.linalg.norm(x)))) for x in Xa.T]


def selftest(mutate):
    rng = np.random.default_rng(1153)
    N, k = 400, 8
    A = np.linalg.qr(rng.standard_normal((N, 2 * k)))[0]
    Xa, Xo = A[:, :k], A[:, k:]
    Xb = Xa.copy()
    if mutate == "scramble":
        Xb = Xb[rng.permutation(N)]
    if mutate == "zero":
        Xb = Xb.copy()
        Xb[:, 0] = 0.0 + 1e-300
    th = 0.3
    Xr = Xa.copy()
    Xr[:, 0] = np.cos(th) * Xa[:, 0] + np.sin(th) * Xo[:, 0]
    ok = (np.allclose(cosines(Xa, Xb), 1.0, atol=1e-9)
          and np.allclose(cosines(Xa, Xo), 0.0, atol=1e-9)
          and abs(cosines(Xa, Xr).min() - np.cos(th)) < 1e-9)
    print("selftest", "passed" if ok else "FAILED", f"(mutate {mutate or 'none'})")
    return 0 if ok else 1


def main():
    args = sys.argv[1:]
    mutate = next((a.split("=")[1] for a in args if a.startswith("--mutate=")), "")
    if "--selftest" in args:
        return selftest(mutate)
    k = int(args[args.index("--k") + 1]) if "--k" in args else 8
    paths = [a for a in args if a.endswith(".npz")]
    a, b = (np.load(p) for p in paths[:2])
    Xa, Xb = a["X"][:, :k], b["X"][:, :k]
    c = cosines(Xa, Xb)
    print(f"sigma A {np.array2string(a['sigma'][:k], precision=3)}")
    print(f"sigma B {np.array2string(b['sigma'][:k], precision=3)}")
    print(f"principal cosines of the first {k} directions: {np.array2string(c, precision=4)}")
    print(f"each column of A against B's span: {np.array2string(np.array(per_column(Xa, Xb)), precision=4)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
