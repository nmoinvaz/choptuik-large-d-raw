import sys
sys.path.insert(0, "/Users/nathan/Source/choptuik-1128d/solver/factored_s")
import stokes_mp as S
from flint import acb, ctx
ctx.prec = S.PREC
LAM = {3: [(2.217642, 3.887561), (2.237009, 11.278647)],
       5: [(2.206729, 3.819348), (2.196877, 11.463498), (2.216231, 18.730978)]}
for M in (3, 5):
    lam = [acb(r, s * i) for r, i in LAM[M] for s in (1, -1)]
    data = S.load_blocks("/Users/nathan/Source/out-1128s/s", M)
    sep = [d for d in data if d["gap"] >= S.GAP]
    print(f"M = {M}: D " + " ".join(f"{d['D']:g}" for d in sep) + "; not separated: " + " ".join(f"{d['D']:g}" for d in data if d["gap"] < S.GAP))
    print("  phases Im(lambda_i - lambda_1) ln n mod 2 pi per D (lambda_1 the slow mode with Im > 0):")
    import math
    for d in sep:
        ln = math.log(float(d["n"].mid()))
        print(f"   D {d['D']:7g}: " + " ".join(f"{((float(x.imag.mid()) - LAM[M][0][1]) * ln) % (2 * math.pi):5.2f}" for x in lam[1:]))
    for pair in range(len(lam) // 2):
        print(f"  pair {pair + 1}: " + "; ".join(f"{sep[a]['D']:g}->{sep[b]['D']:g} ({s:.2f})" for a, b, s in S.windows(lam, sep, pair)))
