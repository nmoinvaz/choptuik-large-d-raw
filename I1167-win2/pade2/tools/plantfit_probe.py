"""plantfit_probe.py DIR: the plant fit's 26 x 12 real system (pg.Plant.fit) solved by numpy's lstsq and by la.lstsq (double-double), for the nine
plants: cond and the largest relative difference of the solutions (the float64 solve is off by that much, in digits that differ between platforms)."""
import sys, time
import numpy as np
D = sys.argv[1]            # a checkout's solver/inner_amp (its ../proof holds la.py)
sys.path.insert(0, D); sys.path.insert(0, D + "/../proof")
sys.argv = ["x"]
import mpmath as mp
import pade_twin_peak as P
import la
tc, pg, pp = P.tc, P.tc.pg, P.tc.pp
# the fit's matrices, as pg.Plant.fit builds them, solved by numpy's lstsq and by la.lstsq (double-double)
for wf in (0.99, 1.0, 1.01):
    for kind in ("chord2", "arcjump", "arc"):
        pl, sig = tc.plant(wf, kind)
        M, K = pl.M, 12
        real = tc.real_sig()[wf]
        cols = [pp.polymul(pl.pref, pl.mom[m], K + 1) for m in range(M)]
        A = np.array([[complex(cols[m][k] / abs(real[k])) for m in range(M)] for k in range(K + 1)])
        b = np.array([complex(real[k] / abs(real[k])) for k in range(K + 1)])
        Ar = np.block([[A.real, -A.imag], [A.imag, A.real]]); br = np.concatenate([b.real, b.imag])
        x_np = np.linalg.lstsq(Ar, br, rcond=None)[0]
        try:
            x_dd = la.lstsq(Ar, br, cov=False, rtol=1e-3).x
            d = np.max(np.abs(x_dd - x_np)) / np.max(np.abs(x_dd))
            sv = np.linalg.svd(Ar, compute_uv=False)
            print(f"wf {wf} {kind:8s} M {M} rows {Ar.shape} cond {sv[0]/sv[-1]:.1e}: max|x_dd - x_np|/max|x| {d:.1e}")
        except Exception as e:
            print(f"wf {wf} {kind}: la.lstsq raised {type(e).__name__}: {str(e)[:150]}")
