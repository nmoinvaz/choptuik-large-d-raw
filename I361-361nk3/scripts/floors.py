"""floors.py REPO_INNER_CONV CENTER.json RHO...: nk_second.py's far-column classes of a center of nk_point.py, in floats.
farj and farm need no block and no inverse.  Also the c -> c and Y -> c coupling floors (kappa = 1) and the Y norms."""
import json, sys
from fractions import Fraction
import numpy as np
from scipy.signal import fftconvolve

sys.path.insert(0, sys.argv[1])
import nk_second as ns

o = json.load(open(sys.argv[2])); r0 = float(Fraction(o["rho"])); w = float(o["omega"])
J = max(v[0] for v in o["Y"]) + 1; M = max(abs(v[1]) for v in o["Y"])
Y0 = np.zeros((J, 2 * M + 1), complex)
for v in o["Y"]: Y0[v[0], M + v[1]] = complex(v[2], v[3])
for rs in sys.argv[3:]:
    rho = float(Fraction(rs)); Y = Y0 * (rho / r0) ** np.arange(J)[:, None]
    fl = ns.Float(rho, w); c = np.zeros((J, 2 * M + 1), complex); c[0, M] = 1
    for it in range(400):
        Gc = ns.pad(fl.C(fftconvolve(fftconvolve(Y, Y), c)) / 4, J, M); Gc[0, M] += 1; d = np.abs(Gc - c).sum(); c = Gc
        if d < 1e-15: break
    q = fl.products(Y, c)
    n = lambda a: float(np.abs(a).sum())
    nc, nY, nZ, nP, nY2 = n(c), n(Y), n(q["Z"]), n(q["P1"]), n(q["Y2"])
    row = lambda a: np.abs(a).sum(1)
    P, Y2 = row(q["P1"]), row(q["Y2"])
    cp = float(sum(0.5 * rho / p * P[p - 1] for p in range(1, len(P) + 1)))          # Y column -> c rows, kappa 1
    cc = float(sum(0.25 * rho / p * Y2[p - 1] for p in range(1, len(Y2) + 1)))       # c column -> c rows
    ny = lambda Mw: nc * nc / (rho * w * (Mw + 1 - 2 * M))
    print(f"rho {rs}: nc {nc:.4f} nY {nY:.3f} nZ {nZ:.1f} nP {nP:.2f} nY2 {nY2:.1f}; Y->c floor {cp:.4f} c->c floor {cc:.4f}; "
          f"farm_Y at Mw 1000: {ny(1000):.3f} + kappa_o {cp:.3f}; farj_Y at Jw 200: {nc * nc / (rho * 401) + 0.5 * rho * 16 * nP / 202:.3f}")
