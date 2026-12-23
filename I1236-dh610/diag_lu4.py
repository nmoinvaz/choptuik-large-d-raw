import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import numpy as np
import complexd as cd
import complexd_check as cc
s, zh, zl = cc.fixture(32, "/home/nathan/Source/out-1236")
zh, zl = np.asarray(zh), np.asarray(zl)
n = len(zh)
d = np.load("j_post.npz"); Jh, Jl, Ch, Cl = d["Jh"], d["Jl"], d["Ch"], d["Cl"]
idx = np.arange(1, n + 1, dtype=float)
Lh, _ = cd.lift(s, idx, np.zeros(n)); Lh = np.asarray(Lh)
pos = [None] * n
for i, v in enumerate(Lh):
    if v > 0: pos[int(v) - 1] = i
rmap = {}
for j in range(n):
    cj = pos[j]
    ra = np.nonzero(Jh[:, j])[0]; rb = np.nonzero(Ch[:, cj])[0]
    ka = list(zip(Jh[ra, j], Jl[ra, j])); kb = list(zip(Ch[rb, cj], Cl[rb, cj]))
    if len(set(ka)) != len(ka): continue
    ma = {k: r for k, r in zip(ka, ra)}
    for k, r in zip(kb, rb):
        if k in ma: rmap[int(ma[k])] = int(r)
print("rows mapped", len(rmap))
rng = np.random.default_rng(1)
bh = rng.standard_normal(n); bl = bh * 1e-17 * rng.standard_normal(n)
s.newton(zh, zl)
xr = [np.asarray(v) for v in s.lu_solve(bh, bl)]
ch, cl = cd.lift(s, zh, zl)
s.factor_c(ch, cl, 0.0, 0.0, 0)
n2 = 2 * n
bch = np.zeros(n2); bcl = np.zeros(n2)
for i, r in rmap.items(): bch[r] = bh[i]; bcl[r] = bl[i]
xc = [np.asarray(v) for v in s.lu_solve(bch, bcl)]
ph = np.array(pos)
dh = xc[0][ph] != xr[0]; dl = xc[1][ph] != xr[1]
rel = np.abs((xc[0][ph]-xr[0])+(xc[1][ph]-xr[1]))/np.maximum(np.abs(xr[0]),1e-300)
print("hi differ", int(dh.sum()), "lo differ", int(dl.sum()), "max rel", float(rel.max()))
im = np.ones(n2, bool); im[ph] = False
print("max |im part|", float(np.abs(xc[0][im]).max()))
