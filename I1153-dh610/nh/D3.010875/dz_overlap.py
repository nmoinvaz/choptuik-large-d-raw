#!/usr/bin/env python3
"""#1153: how much of a Newton step lies along the Jacobian's weakest right singular vectors (saved states, no solve).

    python3 -I dz_overlap.py FROM.npz TO.npz --lam 0.125 WEAK.npz [WEAK.npz ...] [--out FILE.md]
    python3 -I dz_overlap.py --selftest [--mutate=swap|perm]

dz = (TO - FROM) / lam over all unknowns (z, then Delta). WEAK.npz is a jac_diag output: sigma (n,) ascending and X (N, n), unit
columns. Printed per file: sigma_0..2, |<dz, v_j>| / |dz| for j = 0..2, the norm of dz projected on the span of the first 3 and of
all n columns (over |dz|), and for v_0: its share of squared norm in p1 (the first M entries), its lag-1 correlation over p1's
grid points, its Delta entry. The selftest plants dz = v_0 (overlap 1), dz = 0.6 v_1 + 0.8 w (w orthogonal to X: overlaps 0, 0.6, 0,
span of 3 0.6), and a v_0 with a known p1 share and alternating sign (lag-1 -1); --mutate=swap swaps v_0 and v_1 and --mutate=perm
permutes dz's entries: each makes it fail (exit 1).
"""
import json
import os
import sys

import numpy as np

arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d  # noqa: E731


def lag1(f):
    f = f - f.mean()
    return float(np.sum(f[1:] * f[:-1]) / np.sum(f * f))


def overlaps(dz, sig, X, M):
    n = np.linalg.norm(dz)
    c = X.T @ dz / n
    p1 = X[:M, 0]
    return dict(sigma=[float(x) for x in sig[:3]], overlap=[float(abs(x)) for x in c[:3]],
                span3=float(np.linalg.norm(c[:3])), span_all=float(np.linalg.norm(c)), n=int(X.shape[1]),
                v0_p1_share=float(np.sum(p1 * p1) / np.sum(X[:, 0] ** 2)), v0_lag1_p1=lag1(p1), v0_delta=float(X[-1, 0]))


def selftest(mutate):
    rng = np.random.default_rng(7)
    M, N, n = 40, 4 * 40 * 3 + 1, 5
    Q, _ = np.linalg.qr(rng.standard_normal((N, n + 1)))
    X, w = Q[:, :n].copy(), Q[:, n]
    alt = (-1.0) ** np.arange(M)
    v0 = np.zeros(N); v0[:M] = alt; v0[M:] = 0.0
    v0 -= Q[:, 1:n + 1] @ (Q[:, 1:n + 1].T @ v0)
    X[:, 0] = v0 / np.linalg.norm(v0)
    X, _ = np.linalg.qr(X)                     # still spans the same first direction up to sign
    X[:, 0] *= np.sign(X[:M, 0] @ alt)
    sig = np.array([1e-6, 2e-6, 3e-6, 4e-6, 5e-6])
    ok = True
    if mutate == "swap":
        X[:, [0, 1]] = X[:, [1, 0]]
    d1 = X[:, 0].copy()
    r = overlaps(d1, sig, X, M)
    ok &= abs(r["overlap"][0] - 1) < 1e-12 and r["span3"] > 1 - 1e-12
    d2 = 0.6 * X[:, 1] + 0.8 * (w - X @ (X.T @ w)) / np.linalg.norm(w - X @ (X.T @ w))
    if mutate == "perm":
        d2 = rng.permutation(d2)
    r2 = overlaps(d2, sig, X, M)
    ok &= abs(r2["overlap"][0]) < 1e-12 and abs(r2["overlap"][1] - 0.6) < 1e-12 and abs(r2["span3"] - 0.6) < 1e-12
    ok &= r["v0_p1_share"] > 0.99 and r["v0_lag1_p1"] < -0.9
    print("selftest", "passed" if ok else "FAILED", f"(mutate {mutate or 'none'}); overlaps {np.round(r['overlap'], 4)} then {np.round(r2['overlap'], 4)}, span3 {r2['span3']:.4f}")
    return 0 if ok else 1


def load(p):
    z = np.load(p, allow_pickle=True)
    return np.concatenate([np.asarray(z["zh"], dtype=float) + np.asarray(z["zl"], dtype=float)]), int(json.loads(str(z["meta"]))["M"])


def main():
    mutate = next((a.split("=")[1] for a in sys.argv if a.startswith("--mutate=")), "")
    if "--selftest" in sys.argv:
        return selftest(mutate)
    ps = [a for a in sys.argv[1:] if a.endswith(".npz")]
    a, M = load(ps[0]); b, _ = load(ps[1])
    dz = (b - a) / float(arg("--lam"))
    lines = [f"# overlap of dz ({os.path.basename(ps[0])} -> {os.path.basename(ps[1])}, lam {arg('--lam')}, |dz| {np.linalg.norm(dz):.4f}) with the weak right singular vectors", "",
             "| weak file | sigma 0, 1, 2 | overlap v0, v1, v2 | span of 3 | span of all | v0 p1 share | v0 lag-1 (p1) | v0 Delta |", "|---|---|---|---|---|---|---|---|"]
    for p in ps[2:]:
        w = np.load(p)
        r = overlaps(dz, w["sigma"], w["X"], M)
        lines.append(f"| {os.path.basename(p)} | " + ", ".join(f"{x:.4e}" for x in r["sigma"]) + " | " + ", ".join(f"{x:.4f}" for x in r["overlap"]) +
                     f" | {r['span3']:.4f} | {r['span_all']:.4f} ({r['n']}) | {r['v0_p1_share']:.4f} | {r['v0_lag1_p1']:.4f} | {r['v0_delta']:.2e} |")
    print("\n".join(lines))
    if arg("--out"):
        open(arg("--out"), "w").write("\n".join(lines) + "\n")


if __name__ == "__main__":
    sys.exit(main())
