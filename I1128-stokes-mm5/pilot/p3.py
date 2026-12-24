import sys, time
sys.path.insert(0, "/Users/nathan/Source/choptuik-1128d/solver/factored_s")
import stokes_mp as S
from flint import arb, ctx
M = int(sys.argv[1])
ctx.prec = S.PREC
p = [arb(v) for v in S.stored_zero(M)]
bg = S.background(M, p)
G, md = S.modes(bg)
for lam, v in md:
    t = time.time()
    z0 = float(S.XI0) ** 2
    f, n, small = S.series(bg, lam, v, z0)
    print(lam.str(12, radius=False), n, f"{small:.1e}", f"residual {S.residual(bg, p, f, n, S.XI0):.1e}", f"{time.time()-t:.1f} s")
