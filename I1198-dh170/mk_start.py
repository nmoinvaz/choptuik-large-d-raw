#!/usr/bin/env python3
"""Start for a kf 13 polish at C from a neighbouring up70 state: its z with C's meta (C's D, kc, ks, kt, nodes).

    mk_start.py NEIGHBOUR.npz C.npz OUT.npz ROOT.npz

Prints the start's distance from ROOT (C's polished kf 13 root): max |dz| over the 769 unknowns and the Delta offset, exact sums of the
four parts. Exits 1 when the layouts of NEIGHBOUR and C differ (nodes, kt, kc, ks, M).
"""
import sys
from fractions import Fraction

import numpy as np
from hpkernel.driver import load_q, save_q


def exact(z):
    return [sum(Fraction(float(p[i])) for p in z) for i in range(len(z[0]))]


def main():
    nb, c, out, root = sys.argv[1:5]
    zn, mn = load_q(nb)
    zc, mc = load_q(c)
    zr, _ = load_q(root)
    for k in ("nodes", "kt", "kc", "ks", "M"):
        if not np.array_equal(np.asarray(mn[k]), np.asarray(mc[k])):
            print(f"layout differs at {k}: {mn[k]} vs {mc[k]}")
            return 1
    en, er = exact(zn), exact(zr)
    d = [float(a - b) for a, b in zip(en, er)]
    print(f"{nb.split('/')[-1]} (D {float(mn['D'])}) as a start at D {float(mc['D'])}: max|dz| {max(abs(x) for x in d):.4e} "
          f"(index {int(np.argmax(np.abs(d)))}), Delta offset {d[-1]:+.4e}, 2-norm {float(np.sqrt(sum(x * x for x in d))):.4e}")
    save_q(out, zn, dict(mc))
    return 0


if __name__ == "__main__":
    sys.exit(main())
