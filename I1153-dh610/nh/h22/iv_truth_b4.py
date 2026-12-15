#!/usr/bin/env python3
"""#1153 h22: the cubic start of W9 against W9's converged state (mm5's walk), by block of unknowns.

    python3 iv_truth_b4.py BUILT.npz W9.npz W7.npz

Prints max|z_built - z_W9| and max|z_W7 - z_W9| (the copy two steps up) per block of unknowns (the centre, each node, the
horizon, Delta). The unknowns of a converged state hold weak-direction parts that no equation fixes, so a difference is a bound
on the start's distance to that one solution, not on its distance to the solution set.
"""
import os
import sys

HP = os.path.expanduser("~/Source/choptuik-1153-nh/hp")
sys.path.insert(0, HP)
sys.path.insert(0, os.path.join(HP, "i1153"))
import numpy as np  # noqa: E402
from hpkernel.driver import load  # noqa: E402


def blocks(d, M, K):
    parts = [("centre", d[:2 * M])]
    parts += [(f"node {i}", d[2 * M + 4 * M * i:2 * M + 4 * M * (i + 1)]) for i in range(K)]
    parts += [("horizon", d[2 * M + 4 * M * K:-1]), ("Delta", d[-1:])]
    return parts


def main():
    b, w9, w7 = sys.argv[1:4]
    bh, bl, bm = load(b)
    th, tl, tm = load(w9)
    ch, cl, cm = load(w7)
    M, K = int(bm["M"]), len(bm["nodes"])
    db = (bh + bl) - (th + tl)
    dc = (ch + cl) - (th + tl)
    print(f"built {os.path.basename(b)} (D {bm['D']}) against {os.path.basename(w9)} (D {tm['D']}); copy = {os.path.basename(w7)} (D {cm['D']})")
    print(f"max|built - W9| {np.abs(db).max():.3e}, max|W7 - W9| {np.abs(dc).max():.3e}, Delta: built {db[-1]:+.3e}, copy {dc[-1]:+.3e}")
    print("block        built-W9    W7-W9     ratio")
    for (n, x), (_, y) in zip(blocks(db, M, K), blocks(dc, M, K)):
        a, c = np.abs(x).max(), np.abs(y).max()
        print(f"{n:10s} {a:10.3e} {c:10.3e} {a / c if c else float('nan'):8.4f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
