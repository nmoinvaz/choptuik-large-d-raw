"""fbox.py W CENTRE [steps OUT]: F of a centre split into its stored box (rows j < J, |mu| <= M) and outside it, and by
the polished block (90,41); with steps, c is first iterated c -= F_c exactly on the box, steps times, and saved to OUT"""
import sys, time
sys.path.insert(0, sys.argv[1])
import numpy as np
import nk_second as ns

ns.RHO = (1, 48); cen = ns.load_centre(sys.argv[2])


def mag(a): return np.array([[abs(complex(float(z.real.mid()), float(z.imag.mid()))) for z in r] for r in a])


def report(cen, e, tag):
    for name in ("FY", "Fc"):
        F = mag(e[name]); j = np.arange(F.shape[0])[:, None]; m = np.abs(np.arange(-ns.hw(F), ns.hw(F) + 1))[None, :]
        box = (j < cen.J) & (m <= cen.M); blk = (j <= 90) & (m <= 41)
        print(f"{tag} {name}: in (90,41) {F[blk].sum():.2e}, rest of the box {F[box & ~blk].sum():.2e}, outside the box {F[~box].sum():.2e}, "
              f"max outside (90,41) {np.where(blk, 0, F).max():.2e}", flush=True)


t = time.time(); e = cen.exact(); report(cen, e, "start"); print(f"one exact evaluation {time.time() - t:.0f} s")
if len(sys.argv) > 3:
    for it in range(int(sys.argv[3])):
        Fc = e["Fc"]; h = ns.hw(Fc); ci = [a.copy() for a in cen.ci]
        for j in range(cen.J):
            for k in range(2 * cen.M + 1):
                mu = k - cen.M
                if mu < 0 or abs(mu) > h or j >= Fc.shape[0]: continue
                z = Fc[j, h + mu]
                re, im = (int((x.mid() * 2 ** ns.S).floor().unique_fmpz()) for x in (z.real, z.imag))
                if mu == 0: im = 0
                ci[0][j, cen.M + mu] -= re; ci[1][j, cen.M + mu] -= im
                ci[0][j, cen.M - mu] = ci[0][j, cen.M + mu]; ci[1][j, cen.M - mu] = -ci[1][j, cen.M + mu]
        cen = ns.Centre(cen.Yi, (ci[0], ci[1]), cen.wi, cen.rho_num, cen.rho_den)
        e = cen.exact(); report(cen, e, f"step {it + 1}")
    ns.save_centre(cen, sys.argv[4]); print(f"saved {sys.argv[4]}, {time.time() - t:.0f} s")
