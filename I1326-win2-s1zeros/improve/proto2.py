import sys
sys.path.insert(0, r"D:/choptuik-s1zeros/solver/independent_second_zero")
sys.path.insert(0, r".")
import mpmath as mp
import numpy as np
from scipy.optimize import least_squares
import lapl
from proto import cheb_moments, zero_seg  # noqa
mp.mp.dps = 40

sig = lapl.load_sigma(r"D:/choptuik-large-d-raw/I82-win2/sigF_w1.10_K45_J1500_p1280.json")[0]
mp.mp.dps = 40
c = lapl.laplace_coeffs(sig)


def res(p, ncoef=23, lo=12):
    za, zp = complex(p[0], p[1]), complex(p[2], p[3])
    with mp.workdps(30):
        M, m, h = cheb_moments(c[:ncoef], mp.mpc(za), mp.mpc(zp))
    out = []
    for k in range(lo, ncoef):
        out += [float(M[k].real), float(M[k].imag)]
    return np.array(out)


for start in [(0.8, 0.0, 1.64, 1.19), (1.0, 0.2, 1.57, 1.10)]:
    r = least_squares(res, start, method="lm", xtol=1e-12, ftol=1e-14, max_nfev=400, diff_step=1e-7)
    za, zp = complex(r.x[0], r.x[1]), complex(r.x[2], r.x[3])
    M, m, h = cheb_moments(c, mp.mpc(za), mp.mpc(zp))
    print("start", start, "-> za", za, "zp", zp, "cost", r.cost)
    print("  |M_k|:", " ".join(f"{float(abs(M[k])):.2e}" for k in range(23)))
    for x0, name in [(13.466 - 0.0137j, "second"), (18.2 + 1.2j, "third")]:
        for K in (18, 20, 22):
            z = zero_seg(M, m, h, K, x0)
            print("  ", name, "K", K, mp.nstr(z, 10) if z is not None else None, flush=True)
