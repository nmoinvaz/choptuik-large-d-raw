import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import numpy as np
import complexd as cd
import complexd_check as cc
cc.OUT = "/home/nathan/Source/out-1236"
s, zh, zl = cc.fixture(32, cc.OUT)
zh, zl = np.asarray(zh), np.asarray(zl)
ch, cl = cd.lift(s, zh, zl)
M = 32
Jh, Jl = s.jacobian(zh, zl)
Ch, Cl = s.jacobian_c(ch, cl, 0.0, 0.0)
Jh, Jl, Ch, Cl = [np.asarray(x) for x in (Jh, Jl, Ch, Cl)]
bl, tail = cd.blocks(s, M)
n = len(zh)
# real blocks: centre 2M, K nodes 4M, right 2M, Delta
K = len(bl) - 2
rb, o = [], 0
for sz in [2 * M] + [4 * M] * K + [2 * M]:
    rb.append((o, o + sz)); o += sz
assert o + 1 == n
cmap = []
for (a, b), (ca, cb) in zip(rb, bl):
    cmap += list(range(ca, ca + (cb - ca) // 2))
cmap.append(tail)
bad = []
for j in range(n):
    r = np.nonzero(Jh[:, j] != 0)[0]
    c = np.nonzero(Ch[:, cmap[j]] != 0)[0]
    a = np.lexsort((Jl[r, j], Jh[r, j])); b = np.lexsort((Cl[c, cmap[j]], Ch[c, cmap[j]]))
    ha, la = Jh[r, j][a], Jl[r, j][a]; hb, lb = Ch[c, cmap[j]][b], Cl[c, cmap[j]][b]
    if len(ha) != len(hb) or not np.array_equal(ha, hb) or not np.array_equal(la, lb):
        d = float(np.abs(la - lb).max()) if len(la) == len(lb) else float("nan")
        bad.append((j, len(r), len(c), d))
print("columns of 1281 whose (hi, lo) multiset differs:", len(bad))
def blk(j):
    for i, (a, b) in enumerate(rb):
        if a <= j < b: return i, j - a
    return len(rb), 0
from collections import Counter
cnt = Counter(blk(j)[0] for j, *_ in bad)
print("by real block (0 centre, 1..K nodes, K+1 right):", dict(cnt), flush=True)
for j, nr, nc, d in bad[:12]:
    print("  col", j, "block", blk(j), "nnz real/complex", nr, nc, "max |lo diff|", f"{d:.2e}")
print("max |lo diff| over bad columns:", max(d for *_, d in bad if d == d) if bad else 0)
