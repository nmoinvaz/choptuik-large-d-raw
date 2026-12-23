import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import numpy as np
import complexd as cd
import complexd_check as cc
M = 32
cc.OUT = "/home/nathan/Source/out-1236"
s, zh, zl = cc.fixture(M, cc.OUT)
zh, zl = np.array(zh), np.array(zl)
ch, cl = cd.lift(s, zh, zl)
Jh, Jl = s.jacobian_c(ch, cl, 0.0, 0.0)
Jh, Jl = np.asarray(Jh), np.asarray(Jl)
rows, cols = cd.order(s, M)
Jh, Jl = Jh[np.ix_(rows, cols)], Jl[np.ix_(rows, cols)]
n = Jh.shape[0] // 2
d = np.abs(Jl[:n, :n] - Jl[n:, n:])
bl, tail = cd.blocks(s, M)
sizes = [(b - a) // 2 for a, b in bl]
cb = np.cumsum([0] + sizes)
print("column blocks (size):", sizes, "tail 1 (a_h) + 1 (Delta)")
nr = n - 1
rg = [(0, 4 * M)] 
rb = [(i * 4 * M, (i + 1) * 4 * M) for i in range((n - 1) // (4 * M))] + [(n - 1, n)]
print(f"{n} rows: {len(rb)-1} groups of {4*M} then 1 phase row; real eq groups")
print("max |lo diff| per (row group, column block); rows down, columns across (x1e-30)")
for i, (r0, r1) in enumerate(rb):
    line = []
    for j in range(len(sizes)):
        c0, c1 = cb[j], cb[j + 1]
        line.append(d[r0:r1, c0:c1].max() * 1e30 if c1 > c0 else 0)
    line.append(d[r0:r1, n - 1:n].max() * 1e30)
    print(i, " ".join(f"{x:7.1f}" for x in line))
print("largest 10 entries (row, col, lo diff, |hi|):")
idx = np.dstack(np.unravel_index(np.argsort(-d, axis=None)[:10], d.shape))[0]
for r, c in idx:
    print(r, c, f"{d[r, c]:.2e}", f"{abs(Jh[r, c]):.2e}")
