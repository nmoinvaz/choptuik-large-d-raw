#!/usr/bin/env python3
"""The kappa order of the tail-drop root at k_c 55, D 16: root = r0 + A kappa^p, from ell_orth.py root records.
usage: python3 kappa_order.py KAPPA=ROOTS.jsonl ... [--floor=3e-5] [--lref=2.2436]
Prints each kappa's root, the three-point p of each consecutive triple (p solving
(r1 - r2) / (r2 - r3) = (k1^p - k2^p) / (k2^p - k3^p) by bisection on [0.5, 12]) and the least-squares p on a 0.001
grid in [0.5, 8] with r0 and A fitted linearly."""
import json
import sys

import numpy as np


def root_of(fn, floor, lref):
    out = None
    for l in open(fn):
        if l.strip():
            r = json.loads(l)
            if r.get("kind") == "root" and abs(r["floor"] - floor) < 1e-15 and abs(r["lref"] - lref) < 1e-12:
                out = r["root"]
    return out


def p3(k, r):
    q = (r[0] - r[1]) / (r[1] - r[2])
    f = lambda p: (k[0] ** p - k[1] ** p) / (k[1] ** p - k[2] ** p) - q
    lo, hi = 0.5, 12.0
    if f(lo) * f(hi) > 0:
        return None
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    o = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
    floor, lref = float(o.get("floor", 3e-5)), float(o.get("lref", 2.2436))
    pts = sorted(((float(a.split("=")[0]), root_of(a.split("=", 1)[1], floor, lref)) for a in args), reverse=True)
    for k, r in pts:
        print(f"kappa {k}: root {r!r}")
    pts = [(k, r) for k, r in pts if r is not None]
    k = np.array([p[0] for p in pts])
    r = np.array([p[1] for p in pts])
    for i in range(len(k) - 2):
        print(f"three-point p over kappa {k[i]}, {k[i + 1]}, {k[i + 2]}: {p3(k[i:i + 3], r[i:i + 3])}")
    if len(k) >= 3:
        best = None
        for p in np.arange(0.5, 8.0005, 0.001):
            X = np.stack([np.ones_like(k), k ** p], axis=1)
            c, *_ = np.linalg.lstsq(X, r, rcond=None)
            res = float(np.sqrt(np.mean((X @ c - r) ** 2)))
            if best is None or res < best[0]:
                best = (res, p, c)
        print(f"least squares: p {best[1]:.3f}, r0 {best[2][0]!r}, A {best[2][1]:.4e}, rms {best[0]:.2e}")


if __name__ == "__main__":
    main()
