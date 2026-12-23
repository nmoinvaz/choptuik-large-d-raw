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
Jh, Jl = [np.asarray(x) for x in s.jacobian(zh, zl)]
Ch, Cl = [np.asarray(x) for x in s.jacobian_c(ch, cl, 0.0, 0.0)]
z0 = np.zeros_like(zh)
q = s.jacobian_q(zh, zl, z0, z0)
q = [np.asarray(x) for x in q]
print("jacobian_q parts:", len(q), q[0].shape, flush=True)
Q = q[:4]
from multidouble import dd_add
bl, tail = cd.blocks(s, M); n = len(zh); K = len(bl) - 2
rb, o = [], 0
for sz in [2 * M] + [4 * M] * K + [2 * M]:
    rb.append((o, o + sz)); o += sz
cmap = []
for (a, b), (ca, cb) in zip(rb, bl):
    cmap += list(range(ca, ca + (cb - ca) // 2))
cmap.append(tail)
# dd rounding of the qd entry: hi+lo from parts 0..3 summed exactly enough in float: use dd_add chain
def to_dd(Q, idx):
    h, l = Q[0][idx], Q[1][idx]
    for p in (2, 3):
        h, l = dd_add(np.atleast_1d(h), np.atleast_1d(l), np.atleast_1d(Q[p][idx]), np.zeros(1))
    return h, l
er, ec, nr_bad, nc_bad, tot = 0.0, 0.0, 0, 0, 0
worst_c = []
for j in range(n):
    r = np.nonzero(Jh[:, j] != 0)[0]
    c = np.nonzero(Ch[:, cmap[j]] != 0)[0]
    qh, ql = to_dd(Q, (r, j))
    a = np.argsort(Jh[r, j], kind="stable"); b = np.argsort(Ch[c, cmap[j]], kind="stable")
    qa_h, qa_l = qh[a], ql[a]
    dr = np.abs((Jh[r, j][a] - qa_h) + (Jl[r, j][a] - qa_l))
    dc = np.abs((Ch[c, cmap[j]][b] - qa_h) + (Cl[c, cmap[j]][b] - qa_l))
    er = max(er, dr.max()); ec = max(ec, dc.max())
    nr_bad += int((dr > 1e-30).sum()); nc_bad += int((dc > 1e-30).sum()); tot += len(r)
    if dc.max() > 1e-30: worst_c.append((float(dc.max()), j))
print(f"entries {tot}; real dd J vs qd: max |diff| {er:.2e}, entries above 1e-30: {nr_bad}; complex dd J vs qd: max {ec:.2e}, above 1e-30: {nc_bad}", flush=True)
print("worst complex columns:", sorted(worst_c)[-6:], flush=True)
