#!/usr/bin/env python3
"""Start for a kf 13 polish at C: a neighbour's polished root moved to C's D by the secant slope of two stored dd states, exact in rationals.

    mk_move.py C.npz ROOT.npz OUT.npz NBROOT.npz DD_A.npz DD_B.npz

z = NBROOT + (z_A - z_B) / (D_A - D_B) * (D_C - D_NB), with D_NB the D of NBROOT's meta; C's meta is used. A and B are the dd states of the same layout. Prints the distance of
the start from ROOT (C's polished kf 13 root): max |dz| over the unknowns and the Delta offset, exact. Exits 1 when a layout differs.
"""
import sys
from fractions import Fraction

import numpy as np
from hpkernel.driver import load_q, save_q

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from mk_interp import exact, split4  # noqa: E402


def main():
    c, root, out, nbr, a, b = sys.argv[1:]
    zc, mc = load_q(c)
    er = exact(load_q(root)[0])
    L = {}
    for k, p in (("nb", nbr), ("a", a), ("b", b)):
        z, m = load_q(p)
        for key in ("nodes", "kt", "kc", "ks", "M"):
            if not np.array_equal(np.asarray(m[key]), np.asarray(mc[key])):
                print(f"{p}: layout differs at {key}")
                return 1
        L[k] = (exact(z), Fraction(float(m["D"])))
    DC = Fraction(float(mc["D"]))
    t = (DC - L["nb"][1]) / (L["a"][1] - L["b"][1])
    v = [x + t * (y - w) for x, y, w in zip(L["nb"][0], L["a"][0], L["b"][0])]
    d = [float(x - y) for x, y in zip(v, er)]
    print(f"slope weight {float(t):.5f}: max|dz| {max(abs(x) for x in d):.4e} (index {int(np.argmax(np.abs(d)))}), Delta offset {d[-1]:+.4e}, "
          f"2-norm {float(np.sqrt(sum(x * x for x in d))):.4e}")
    save_q(out, split4(v), dict(mc))
    return 0


if __name__ == "__main__":
    sys.exit(main())
