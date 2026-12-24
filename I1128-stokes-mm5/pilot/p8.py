import sys, itertools
sys.path.insert(0, "/Users/nathan/Source/choptuik-1128d/solver/factored_s")
import stokes_mp as S
from flint import acb, acb_mat, arb, ctx
M = int(sys.argv[1])
ctx.prec = S.PREC
lam, V, A = S.load_rows("/Users/nathan/Source/out-1128d", M, "")
want = S.rows_of(A)
data = S.load_blocks("/Users/nathan/Source/out-1128s/s", M)
m = len(lam)
sigma = sum((x.real for x in lam), arb(0)) / m
ln_base = ((arb(1) - arb("0.49")) / arb("0.49")).log() / 2

def fit(pts, orders, bg, rate=1, qs=None):
    N = len(pts); n0 = pts[0]["n"]
    keys = [(j, t) for j in range(m) for t in range(orders[j // 2])]
    nb = len(keys) + bg
    if nb > N: return None
    rows = []
    for d in pts:
        x = (d["n"] / n0).log()
        r = [((acb(sigma) - lam[j] - t) * acb(x)).exp() for j, t in keys]
        r += [(acb(sigma) * acb(x)).exp() * acb((-(d["n"] - n0) * ln_base * rate).exp()) * acb((-k * x).exp()) for k in range(bg)]
        rows.append([S.mid(v) for v in r])
    B = acb_mat(rows)
    y = acb_mat([[S.mid((acb(sigma) * acb((d["n"] / n0).log())).exp() * d["Y"][l, k]) for l in range(m) for k in range(m)] for d in pts])
    BH = B.conjugate().transpose()
    C = S.solve(BH * B, BH * y)
    res = B * C - y
    norm = lambda X: sum((abs(X[i, j]) ** 2 for i in range(X.nrows()) for j in range(X.ncols())), arb(0))
    resid = float((norm(res) / norm(y)).mid()) ** 0.5
    out = []
    for j in range(m):
        u = keys.index((j, 0))
        F = acb_mat([[S.mid(C[u, l * m + k]) for k in range(m)] for l in range(m)])
        vals, vec = (F.conjugate().transpose() * F).eig(right=True, algorithm="approx")
        order = sorted(range(m), key=lambda i: -float(vals[i].real.mid()))
        top = max(float(vals[order[0]].real.mid()), 0.0)
        out.append(([S.mid(vec[l, order[0]].conjugate()) for l in range(m)], (max(float(vals[order[1]].real.mid()), 0.0) / top) ** 0.5))
    return out, resid

names = ["slow", "second", "third"]
npairs = m // 2
for dmin in (0, 50, 80):
    pts = [d for d in data if d["D"] >= dmin and d["D"] <= 500 and d["gap"] >= S.GAP]
    for orders in ([1]*npairs, [2]*npairs, [3]+[2]*(npairs-1), [2]+[1]*(npairs-1)):
        for bg in (0, 1, 2):
            f = fit(pts, orders, bg)
            if f is None: continue
            modes, resid = f
            print(f"D>={dmin} {orders} bg {bg} pts {len(pts)} resid {resid:.1e} " + "; ".join(
                f"{names[k]} {float(S.sine(want[2*k], modes[2*k][0])):.2e}/{modes[2*k][1]:.1e}" for k in range(npairs)))
