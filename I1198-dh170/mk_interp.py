#!/usr/bin/env python3
"""Start for a kf 13 polish at C from neighbouring up70 states of the same layout, moved to C's D by a polynomial in D (Lagrange through
the given states), exact in rationals and split into four float64 parts. C's meta (D, kc, ks, kt, nodes) is used.

    mk_interp.py C.npz ROOT.npz OUT.npz NEIGHBOUR.npz [NEIGHBOUR.npz ...]

One neighbour: a zeroth-order move (mk_start.py's start). Two: a line through them. Three: a parabola. Prints the start's distance from ROOT
(C's polished kf 13 root): max |dz| over the unknowns and the Delta offset, exact. Exits 1 when a layout differs from C's.
"""
import sys
from fractions import Fraction

import numpy as np
from hpkernel.driver import load_q, save_q


def exact(z):
    return [sum(Fraction(float(p[i])) for p in z) for i in range(len(z[0]))]


def split4(v):
    out = []
    for x in v:
        parts = []
        for _ in range(4):
            f = float(x)
            parts.append(f)
            x -= Fraction(f)
        out.append(parts)
    return [np.array([o[k] for o in out]) for k in range(4)]


def main():
    c, root, out, *nbs = sys.argv[1:]
    zc, mc = load_q(c)
    er = exact(load_q(root)[0])
    Ds, es = [], []
    for nb in nbs:
        zn, mn = load_q(nb)
        for k in ("nodes", "kt", "kc", "ks", "M"):
            if not np.array_equal(np.asarray(mn[k]), np.asarray(mc[k])):
                print(f"{nb}: layout differs at {k}")
                return 1
        Ds.append(Fraction(float(mn["D"])))
        es.append(exact(zn))
    D0 = Fraction(float(mc["D"]))
    w = []
    for i, Di in enumerate(Ds):
        li = Fraction(1)
        for j, Dj in enumerate(Ds):
            if j != i:
                li *= (D0 - Dj) / (Di - Dj)
        w.append(li)
    v = [sum(wi * e[k] for wi, e in zip(w, es)) for k in range(len(er))]
    d = [float(a - b) for a, b in zip(v, er)]
    print(f"{len(nbs)} neighbours, weights {[float(x) for x in w]}: max|dz| {max(abs(x) for x in d):.4e} (index {int(np.argmax(np.abs(d)))}), "
          f"Delta offset {d[-1]:+.4e}, 2-norm {float(np.sqrt(sum(x * x for x in d))):.4e}")
    save_q(out, split4(v), dict(mc))
    return 0


if __name__ == "__main__":
    sys.exit(main())
