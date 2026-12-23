import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import numpy as np
import complexd as cd
import complexd_check as cc
s, zh, zl = cc.fixture(32, "/home/nathan/Source/out-1236")
zh, zl = np.asarray(zh), np.asarray(zl)
d = np.load("j_post.npz")
Jh, Jl = d["Jh"], d["Jl"]
n = len(zh)
H, L = s.residual_jet([zh], [zl], 3, 0)
bh, bl_ = -np.asarray(H[1]), -np.asarray(L[1])
s.newton(zh, zl)
xr = s.lu_solve(bh, bl_)
xr = (np.asarray(xr[0]), np.asarray(xr[1]))
# complex layout mapping
idx = np.arange(1, n + 1, dtype=float)
Lh, _ = cd.lift(s, idx, np.zeros(n)); Lh = np.asarray(Lh)
pos = [None] * n
for i, v in enumerate(Lh):
    if v > 0: pos[int(v) - 1] = i
bl, tail = cd.blocks(s, 32)
half = {}
for a, b in bl:
    for i in range(a, a + (b - a) // 2): half[i] = i + (b - a) // 2
half[tail] = tail + 1
n2 = 2 * n
# row map: residual rows use the same layout as state? use the complex J's own map (monotone) from diag_j3 approach
Ch, Cl = d["Ch"], d["Cl"]
rmap = {}
for j in range(n):
    cj = pos[j]
    ra = np.nonzero(Jh[:, j])[0]; rb = np.nonzero(Ch[:, cj])[0]
    ka = list(zip(Jh[ra, j], Jl[ra, j])); kb = list(zip(Ch[rb, cj], Cl[rb, cj]))
    if len(set(ka)) != len(ka): continue
    ma = {k: r for k, r in zip(ka, ra)}
    for k, r in zip(kb, rb):
        if k in ma: rmap[int(ma[k])] = int(r)
# fill rows not in the map (zero rows of J): assign remaining complex rows in order
used = set(rmap.values())
free = [r for r in range(n2) if r not in used]
print("mapped rows", len(rmap), "unmapped", n - len(rmap))
