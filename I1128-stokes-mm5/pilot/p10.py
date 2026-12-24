import sys, random
sys.path.insert(0, "/Users/nathan/Source/choptuik-1128d/solver/factored_s")
import stokes_mp as S
from flint import acb, acb_mat, arb, ctx
ctx.prec = S.PREC
random.seed(1)
for M in (3, 5):
    lam, V, A = S.load_rows("/Users/nathan/Source/out-1128d", M, "")
    data = {round(d["D"]): d for d in S.load_blocks("/Users/nathan/Source/out-1128s/s", M)}
    At = A
    for a, b in ((200, 300 if M == 3 else 250), (400, 500)):
        base = S.transfer_rows(data[a], data[b], At)
        for eps in ("1e-12", "1e-9", "1e-6"):
            p = [dict(d, Y=acb_mat([[S.mid(d["Y"][i, j] * (1 + arb(eps) * arb(random.uniform(-1, 1)))) for j in range(M + 1)] for i in range(M + 1)])) for d in (data[a], data[b])]
            r = S.transfer_rows(p[0], p[1], At)
            print(M, a, b, eps, "row change " + " ".join(f"{S.sine(x, y):.1e}" for x, y in zip(r[0][::2], base[0][::2])),
                  "| sine " + " ".join(f"{v:.2e}" for v in base[1][::2]))
