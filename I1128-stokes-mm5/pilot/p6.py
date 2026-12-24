"""which part of M(xi1) depends on the radius: rows M(xi1)^-1 DJ with one DJ per radius and M from four starts"""
import sys, json, time
sys.path.insert(0, "/Users/nathan/Source/choptuik-1128d/solver/factored_s")
import stokes_mp as S
from flint import acb, acb_mat, arb, ctx
M = int(sys.argv[1])
ctx.prec = S.PREC
rec = json.load(open(f"/Users/nathan/Source/out-1128d/stokes_m{M}.json"))
p = [arb(v) for v in rec["p"]]
T0 = time.time()
DJ = {x: S.jumps(M, p, x)[1] for x in S.XI1}
print(f"DJ done [{time.time() - T0:.0f} s]", flush=True)
ctx.prec = S.PREC
for jbg, xi0 in ((90, "0.063"), (60, "0.08"), (90, "0.08"), (60, "0.063")):
    S.J_BG = jbg
    fm, md, info = S.fast_matrix(M, p, S.XI1, xi0=xi0)
    rows = {x: S.rows_of(S.solve(fm[x], DJ[x])) for x in S.XI1}
    out = []
    for x in S.XI1[1:]:
        out.append(f"{x}: " + " ".join(f"{S.sine(rows[S.XI1[0]][i], rows[x][i]):.1e}" for i in range(0, len(md), 2)))
    print(f"J_BG={jbg} xi0={xi0}: sines vs 0.2 (by pair) " + "; ".join(out)
          + f"; residual {max(t['residual'] for t in info):.1e}; terms {max(t['terms'] for t in info)} [{time.time() - T0:.0f} s]", flush=True)
