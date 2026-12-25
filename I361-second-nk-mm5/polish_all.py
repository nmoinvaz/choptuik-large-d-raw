"""polish_all.py W CENTRE OUT [steps]: Newton on the whole stored box -- the block (90,41,40) by its float64 inverse, every
entry outside it by the identity (x -= F_x), with exact F; y0 is read with the column weights of the block (30,21,20)"""
import sys, time
sys.path.insert(0, sys.argv[1])
import numpy as np
import nk_second as ns

ns.RHO = (1, 48); cen = ns.load_centre(sys.argv[2]); t0 = time.time()
b = ns.Bounds(cen, 30, 21, 20, 5.0, 130, 1000, kout=4.0, kfar=16.0, dd=True)
B, DF, d = ns.float_block(cen, 90, 41, 40, 4.0); Aw = np.linalg.inv(d[:, None] * DF / d[None, :]); del DF
print(f"block n = {B.n} inverted, {time.time() - t0:.0f} s", flush=True)
S, M, J = ns.S, cen.M, cen.J
f = lambda x: int((x.mid() * 2 ** S).floor().unique_fmpz())
steps = int(sys.argv[4]) if len(sys.argv) > 4 else 6
for it in range(steps + 1):
    e = cen.exact(); b.e = e; r = ns.block_residual(B, e)
    out = {}
    for name, lim in (("FY", B.MB), ("Fc", B.NB)):
        F = ns.upper(e[name]); j = np.arange(F.shape[0])[:, None]; m = np.abs(np.arange(-ns.hw(F), ns.hw(F) + 1))[None, :]
        out[name] = float(F[~((j <= B.JB) & (m <= lim))].sum())
    print(f"step {it}: block |F| {np.abs(r).sum():.3e}, outside FY {out['FY']:.3e} Fc {out['Fc']:.3e}, Y0 at the small block {b.y0():.3e}, "
          f"{time.time() - t0:.0f} s", flush=True)
    if it: ns.save_centre(cen, sys.argv[3])
    if it == steps: break
    dl = (Aw @ (d * r)) / d
    Yi, ci = [list(map(np.copy, p)) for p in (cen.Yi, cen.ci)]; wi = cen.wi - int(round(float(dl[-1].real) * 2.0 ** S))
    g = lambda x: int(round(float(x) * 2.0 ** S))
    inblk = set()
    for k in range(B.nY):
        if B.ym[k] > 0:
            j, m = int(B.yj[k]), int(B.ym[k]); inblk.add(("Y", j, m)); re, im = g(dl[k].real), g(dl[k].imag)
            Yi[0][j, M + m] -= re; Yi[1][j, M + m] -= im
    for k in range(B.nC):
        m = int(B.cm[k]); j = int(B.cj[k])
        if m >= 0:
            inblk.add(("c", j, m)); z = dl[B.nY + k]; ci[0][j, M + m] -= g(z.real)
            if m: ci[1][j, M + m] -= g(z.imag)
    for kind, T, F in (("Y", Yi, e["FY"]), ("c", ci, e["Fc"])):
        h = ns.hw(F)
        for j in range(min(J, F.shape[0])):
            for m in range(1 if kind == "Y" else 0, min(M, h) + 1, 2):
                if (kind, j, m) in inblk: continue
                z = F[j, h + m]; T[0][j, M + m] -= f(z.real)
                if m: T[1][j, M + m] -= f(z.imag)
    for T in (Yi, ci):
        for j in range(J):
            T[0][j, :M] = T[0][j, M + 1:][::-1]; T[1][j, :M] = -T[1][j, M + 1:][::-1]
    cen = ns.Centre((Yi[0], Yi[1]), (ci[0], ci[1]), wi, cen.rho_num, cen.rho_den)
