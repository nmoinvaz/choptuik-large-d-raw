import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import numpy as np
import complexd as cd
import complexd_check as cc
s, zh, zl = cc.fixture(32, "/home/nathan/Source/out-1236")
d = np.load("j_post.npz")
Jh, Jl, Ch, Cl = d["Jh"], d["Jl"], d["Ch"], d["Cl"]
n = len(zh)
idx = np.arange(1, n + 1, dtype=float)
Lh, _ = cd.lift(s, idx, np.zeros(n)); Lh = np.asarray(Lh)
pos = {int(v) - 1: i for i, v in enumerate(Lh) if v > 0}
rmap = {}; conflicts = 0; dups = 0
for j in range(n):
    cj = pos[j]
    ra = np.nonzero(Jh[:, j])[0]; rb = np.nonzero(Ch[:, cj])[0]
    ka = list(zip(Jh[ra, j], Jl[ra, j])); kb = list(zip(Ch[rb, cj], Cl[rb, cj]))
    if len(set(ka)) != len(ka): dups += 1; continue
    ma = {k: r for k, r in zip(ka, ra)}
    for k, r in zip(kb, rb):
        if k in ma:
            if rmap.setdefault(int(ma[k]), int(r)) != int(r): conflicts += 1
print("columns with duplicate values", dups, "row map entries", len(rmap), "conflicts", conflicts)
# is the map monotone?
ks = sorted(rmap); vs = [rmap[k] for k in ks]
print("monotone", all(a < b for a, b in zip(vs, vs[1:])))
# nonzeros in the off-diagonal quadrants of the complex J
bl, tail = cd.blocks(s, 32)
re_cols = set(pos.values())
off = 0
for cj in re_cols:
    r = np.nonzero(Ch[:, cj])[0]
print("done")
