import sys
sys.path.insert(0, "/Users/nathan/Source/choptuik-1128d/solver/factored_s")
import stokes_mp as S
from flint import acb, acb_mat, arb, ctx
ctx.prec = S.PREC
def dot(a, b): return sum((x.conjugate() * y for x, y in zip(a, b)), acb(0))
def project(row, basis):
    ortho = []
    for b in basis:
        v = list(b)
        for u in ortho:
            c = dot(u, v); v = [S.mid(x - c * y) for x, y in zip(v, u)]
        s = dot(v, v).real.sqrt(); ortho.append([S.mid(x / s) for x in v])
    v = list(row)
    for u in ortho:
        c = dot(u, v); v = [S.mid(x - c * y) for x, y in zip(v, u)]
    return v
for M in (3, 5):
    lam, V, A = S.load_rows("/Users/nathan/Source/out-1128d", M, "")
    want = S.rows_of(A)
    data = S.load_blocks("/Users/nathan/Source/out-1128s/s", M)
    data = [d for d in data if d["D"] <= 500]
    for a, b in zip(data, data[1:]):
        rows = S.transfer_rows(a, b, A)[0]
        out = []
        for j in range(1, len(want) // 2):
            k = 2 * j
            out.append(float(S.sine(project(rows[k], want[:k]), project(want[k], want[:k]))))
        n = float((a["n"] * b["n"]).sqrt().mid())
        print(M, a["D"], b["D"], "slow", f"{float(S.sine(rows[0], want[0])):.3e}", "mod slower:", " ".join(f"{v:.3e} (x n {v*n:.1f})" for v in out))
