import sys, os, json
sys.path.insert(0, "/Users/nathan/Source/choptuik-1128d/solver/factored_s")
import stokes_mp as S
from flint import acb, arb, ctx
M = int(sys.argv[1])
ctx.prec = S.PREC
p = [arb(v) for v in json.load(open(f"/Users/nathan/Source/out-1128d/stokes_m{M}.json"))["p"]] if os.path.exists(f"/Users/nathan/Source/out-1128d/stokes_m{M}.json") else S.refine(M, S.stored_zero(M))[0]
bg = S.background(M, p)
sys_ = S.CS.SysM(M)
for xi0 in ("0.063", "0.08"):
    y0 = [S.mid(v) for v in S.CS.series_state(bg["d"], bg["s"], bg["g"], arb(xi0), S.J_BG, M)]
    for xi1 in ("0.15", "0.2", "0.3"):
        y, _, steps = S.CL.numerics_run(sys_, y0, bg["w"], [], (xi0, arb(0), xi1, xi1), N=S.ORDER, tol=S.TOL) if False else (None, None, None)
        break
    break
for xi1 in ("0.2", "0.25", "0.3"):
    s = S.CS.SysM(M)
    r0, phi0, rho, _ = S.CM.path_for(M)
    m = M + 1
    dirs = [[arb(1) if i == k else arb(0) for i in range(m)] for k in range(m)]
    vals, cols, wcol, _ = S.CM.start_data(M, p, dirs)
    ctx.prec = S.PREC
    col = [list(cols[0]) + [acb(wcol[0])]]
    up, _, n1 = S.CL.numerics_run(s, vals, S.CS.W0() * p[1], col, (r0, phi0, rho, xi1), N=S.ORDER, tol=S.TOL)
    for xi0 in ("0.063", "0.08"):
        y0 = [S.mid(v) for v in S.CS.series_state(bg["d"], bg["s"], bg["g"], arb(xi0), S.J_BG, M)]
        unit = [[acb(int(i == 0)) for i in range(sys_.n)]]
        fwd, _, n2 = S.CL.numerics_run(sys_, y0, bg["w"], unit, (xi0, arb(0), xi1, xi1), N=S.ORDER, tol=S.TOL)
        err = max(float(abs(fwd[i] - up[i]).mid()) for i in range(sys_.nd))
        top = max(float(abs(up[i]).mid()) for i in range(sys_.nd))
        imag = max(float(abs(up[i].imag).mid()) for i in range(sys_.nd))
        print(f"M={M} xi1={xi1} xi0={xi0}: |forward - path| / |y| = {err / top:.2e}; path |Im y| {imag:.2e}; steps {sum(n2)}", flush=True)
