import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import numpy as np
import complexd as cd
import complexd_check as cc
s, zh, zl = cc.fixture(32, "/home/nathan/Source/out-1236")
d = np.load("j_post.npz")
Jh, Jl, Ch, Cl = d["Jh"], d["Jl"], d["Ch"], d["Cl"]
print("shapes", Jh.shape, Ch.shape)
n = len(zh)
idx = np.arange(1, n + 1, dtype=float)
Lh, _ = cd.lift(s, idx, np.zeros(n))
Lh = np.asarray(Lh)
pos = {int(v) - 1: i for i, v in enumerate(Lh) if v > 0}
bad = []
for j in range(n):
    cj = pos[j]
    a = np.stack([Jh[:, j], Jl[:, j]]); b = np.stack([Ch[:, cj], Cl[:, cj]])
    am = a[:, a[0] != 0]; bm = b[:, b[0] != 0]
    oa = np.lexsort((am[1], am[0])); ob = np.lexsort((bm[1], bm[0]))
    if am.shape != bm.shape or not np.array_equal(am[:, oa], bm[:, ob]):
        bad.append(j)
print("columns differing", len(bad), "of", n)
print("first", bad[:20], "last", bad[-10:])
bl, tail = cd.blocks(s, 32)
print("blocks (real state) first", [(a, b) for a, b in bl[:3]], "tail", tail)
# imaginary columns
half_of = {}
for a, b in bl:
    for i in range(a, a + (b - a) // 2):
        half_of[i] = i + (b - a) // 2
half_of[tail] = tail + 1
badi = []
for j in range(n):
    ci = half_of[pos[j]]
    a = np.stack([Jh[:, j], Jl[:, j]]); b = np.stack([Ch[:, ci], Cl[:, ci]])
    am = a[:, a[0] != 0]; bm = b[:, b[0] != 0]
    oa = np.lexsort((am[1], am[0])); ob = np.lexsort((bm[1], bm[0]))
    if am.shape != bm.shape or not np.array_equal(am[:, oa], bm[:, ob]):
        badi.append(j)
print("imaginary columns differing", len(badi), "of", n, "first", badi[:10])
if badi:
    j = badi[0]; ci = half_of[pos[j]]
    a = Jh[:, j] + Jl[:, j]; b = Ch[:, ci] + Cl[:, ci]
    print("col", j, "nnz", int((a != 0).sum()), int((b != 0).sum()), "max abs diff of sorted", float(np.abs(np.sort(a[a != 0]) - np.sort(b[b != 0])).max()))
j = badi[0]; ci = half_of[pos[j]]
a = np.stack([Jh[:, j], Jl[:, j]]); b = np.stack([Ch[:, ci], Cl[:, ci]])
am = a[:, a[0] != 0]; bm = b[:, b[0] != 0]
oa = np.lexsort((am[1], am[0])); ob = np.lexsort((bm[1], bm[0]))
am = am[:, oa]; bm = bm[:, ob]
print("hi differ", int((am[0] != bm[0]).sum()), "lo differ", int((am[1] != bm[1]).sum()))
k = np.nonzero((am[0] != bm[0]) | (am[1] != bm[1]))[0][:5]
for i in k: print(repr(am[0][i]), repr(am[1][i]), "|", repr(bm[0][i]), repr(bm[1][i]))
# rest of im-im quadrant entries vs re-re quadrant of same complex J
j = pos[badi[0]]; ci = half_of[j]
x = np.stack([Ch[:, j], Cl[:, j]]); y = np.stack([Ch[:, ci], Cl[:, ci]])
print("complex re col vs complex im col of the same state entry: nnz", int((x[0]!=0).sum()), int((y[0]!=0).sum()))
