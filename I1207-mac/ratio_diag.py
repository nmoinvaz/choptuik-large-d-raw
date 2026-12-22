"""why structure's ratio reading of Delta is -26: the 1/n series' ratios per K, for gamma and Delta, sigma as given"""
import sys
sys.argv = [sys.argv[0]]
sys.path.insert(0, "/Users/nathan/Source/choptuik-sa-i1207/hp")
import gamma_cut_refit as R
from flint import arb, arb_mat
rows = [r for r in R.load() if r.delta is not None and r.d >= 24]
def fit(pts, k):
    A = R.mids(arb_mat([[n ** (-j) / arb(s) for j in range(k + 1)] for n, _y, s in pts]))
    b = R.mids(arb_mat([[y / arb(s)] for _n, y, s in pts]))
    At = A.transpose(); N = R.mids(At * A)
    c = R.mids(N.solve(R.mids(At * b))); r = A * c - b
    I = N.inv()
    return [c[i, 0] for i in range(k + 1)], max(abs(float(r[i, 0])) for i in range(r.nrows())), [float(I[i, i].mid().sqrt()) for i in range(k + 1)]
for name, f in (("gamma", lambda r: r.y), ("Delta", lambda r: r.delta)):
    pts = [((arb(r.d) - 2), f(r), r.sigma) for r in rows]
    print(name)
    for K in range(14, 25):
        a, mr, sd = fit(pts, K)
        print(f"  K {K} max|r|/s {mr:.2e} ratios", " ".join(f"{float(a[k] / a[k - 1]):.2f}" for k in range(2, min(K, 15) + 1)))
        print("      sd/|a|       ", " ".join(f"{sd[k] / abs(float(a[k])):.0e}" for k in range(2, min(K, 15) + 1)))
