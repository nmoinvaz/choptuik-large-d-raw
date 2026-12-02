"""#1129 basin item, a diagnostic after B1 failed (no bar): where J_full (basin.py kfull, eight parts) and kmat's K
(J_A0 in eight parts + B, central differences in its band columns) differ, entry by entry. Each entry is summed from its
parts in mpmath at 150 digits. Per column block (p1, c0, p, m, c, m_h, Delta) and split into K's B columns and the
others: max|J_full - K| absolute, and relative to the column's max|J_full|.
Usage (from this folder): kdiff.py KFULL.npz K.npz"""
import sys

import numpy as np
from mpmath import mp, mpf

mp.dps = 150


def ent(Kf):
    JA, Bp, cols = Kf["JA"], Kf["B"], [int(c) for c in Kf["cols"]]
    P, L, _ = JA.shape
    out = [[mp.fsum(mpf(float(JA[p, i, j])) for p in range(P)) for j in range(L)] for i in range(L)]
    for c, j in enumerate(cols):
        for i in range(L):
            out[i][j] += mp.fsum(mpf(float(Bp[p, i, c])) for p in range(Bp.shape[0]))
    return out, set(cols)


def main(a):
    Jf, _ = ent(np.load(a[0]))
    Kk, bcols = ent(np.load(a[1]))
    L = len(Jf)
    M = (L - 1) // 6
    names = ["p1", "c0", "p", "m", "c", "m_h"]
    blk = lambda j: names[j // M] if j < 6 * M else "Delta"  # noqa: E731
    rows = {}
    for j in range(L):
        cm = max(abs(Jf[i][j]) for i in range(L))
        d = [abs(Jf[i][j] - Kk[i][j]) for i in range(L)]
        dm = max(d)
        im = d.index(dm)
        key = (blk(j), "B" if j in bcols else "J_A0")
        rel = dm / cm if cm else mpf(0)
        r = rows.setdefault(key, [mpf(0), mpf(0), None, None])
        if dm > r[0]:
            r[0], r[2] = dm, (im, j)
        if rel > r[1]:
            r[1], r[3] = rel, (im, j)
    print(f"kdiff: {a[0]} against {a[1]}: {L}x{L}, {len(bcols)} B columns", flush=True)
    for (b, kind), (dm, rel, wa, wr) in sorted(rows.items(), key=lambda kv: (names + ["Delta"]).index(kv[0][0])):
        if wa is None:
            print(f"  {b:5s} {kind:4s}: J_full = K in every entry", flush=True)
            continue
        print(f"  {b:5s} {kind:4s}: max|J_full - K| {float(dm):.3e} at (row {wa[0]}, col {wa[1]}); relative to the "
              f"column {float(rel):.3e} at (row {wr[0]}, col {wr[1]})", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
