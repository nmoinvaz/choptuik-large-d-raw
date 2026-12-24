import sys
sys.path.insert(0, "/Users/nathan/Source/choptuik-1128d/solver/factored_s")
import stokes_mp as S
from flint import acb, acb_mat, arb, ctx
M = int(sys.argv[1])
ctx.prec = S.PREC
OUT = "/Users/nathan/Source/out-1128d"
lam, V, A = S.load_rows(OUT, M, "")
data = S.load_blocks("/Users/nathan/Source/out-1128s/s", M)
data.sort(key=lambda d: float(d["D"]))
m = len(lam)
tot = sum((x.real for x in lam), arb(0))
prev = None
for d in data:
    g = d["Y"].det() * acb(tot * d["n"].log()).exp()
    r = g ** (arb(1) / m)
    if prev is not None:
        roots = [r * acb(0, 2 * arb.pi() * k / m).exp() for k in range(m)]
        r = min(roots, key=lambda z: float(abs(z / abs(z) - prev / abs(prev)).mid()))
    prev = r
    print(f"D {float(d['D']):8.3f} |g| {float(abs(r).mid()):.5e} arg {float(r.arg().mid()):+.4f} gap {float(d['gap']):.3g}")
    d["Y"] = acb_mat([[S.mid(d["Y"][i, j] / r) for j in range(m)] for i in range(m)])
names = ["slow", "second", "third"]
want = S.rows_of(A)
npairs = m // 2
for dmin in (0, 50, 80, 120):
    pts = [d for d in data if d["D"] >= dmin and d["D"] <= 500 and d["gap"] >= S.GAP]
    for orders in ([1]*npairs, [2]*npairs, [3]+[2]*(npairs-1), [3]*npairs, [4]*npairs, [2]+[1]*(npairs-1)):
        fit = S.fit_modes(pts, lam, orders)
        if fit is None:
            continue
        modes_, resid = fit
        print(f"D>={dmin} {orders} pts {len(pts)} resid {resid:.1e} " + "; ".join(
            f"{names[k]} {float(S.sine(want[2*k], modes_[2*k]['row'])):.2e}/{modes_[2*k]['rank']:.1e}" for k in range(npairs)))
