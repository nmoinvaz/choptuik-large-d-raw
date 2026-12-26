"""vprobe.py REPO_INNER_CONV CENTER.json JB MB NB KAPPA RHO [RHO...] [--save=DIR]
nk_second.py's block of a center of nk_point.py (the c field made by Picard in floats) at each rho: |A_B^-1|'s column sums v,
how good the float64 inverse is (the largest column sum of I - A DF), and v on the block's edge rows.  Forecast only."""
import json, os, sys, time
from fractions import Fraction
import numpy as np
from scipy.signal import fftconvolve

sys.path.insert(0, sys.argv[1])
import nk_second as ns

save = next((a[7:] for a in sys.argv if a.startswith("--save=")), None)
args = [a for a in sys.argv[2:] if not a.startswith("--")]
o = json.load(open(args[0])); JB, MB, NB = map(int, args[1:4]); kb = float(args[4])
r0 = float(Fraction(o["rho"])); w = float(o["omega"])
J = max(v[0] for v in o["Y"]) + 1; M = max(abs(v[1]) for v in o["Y"])
Y0 = np.zeros((J, 2 * M + 1), complex)
for v in o["Y"]: Y0[v[0], M + v[1]] = complex(v[2], v[3])
for rs in args[5:]:
    t0 = time.time(); rho = float(Fraction(rs)); Y = Y0 * (rho / r0) ** np.arange(J)[:, None]
    fl = ns.Float(rho, w); c = np.zeros((J, 2 * M + 1), complex); c[0, M] = 1
    for it in range(400):
        Gc = ns.pad(fl.C(fftconvolve(fftconvolve(Y, Y), c)) / 4, J, M); Gc[0, M] += 1; d = np.abs(Gc - c).sum(); c = Gc
        if d < 1e-15: break
    B = ns.Block(fl, Y, c, JB, MB, NB, kb); DF = B.assemble(fl.products(Y, c)); dw = B.weights()
    DFw = dw[:, None] * DF / dw[None, :]; del DF
    A = np.linalg.inv(DFw); v = np.abs(A).sum(0)
    k = np.linspace(0, B.n - 1, 24).astype(int)
    res = A @ DFw[:, k]; res[k, np.arange(len(k))] -= 1; bad = float(np.abs(res).sum(0).max())
    yv = v[:B.nY]; cv = v[B.nY:-1]
    e = lambda val, sel: float(val[sel].max())
    print(f"rho {rs} block {JB},{MB},{NB} n {B.n}: |A| {v.max():.3e}, |DF| {np.abs(DFw).sum(0).max():.2e}, "
          f"sampled |I - A DF| {bad:.2e}; v on edges: Y j={JB} {e(yv, B.yj == JB):.3g}, Y |mu|>={MB - 1} {e(yv, abs(B.ym) >= MB - 1):.3g}, "
          f"c p={JB} {e(cv, B.cj == JB):.3g}, c |nu|>={NB - 1} {e(cv, abs(B.cm) >= NB - 1):.3g}  ({time.time() - t0:.0f} s)", flush=True)
    if save:
        np.savez(os.path.join(save, f"v_{rs.replace('/', '_')}_{JB}_{MB}_{NB}.npz"), v=v, yj=B.yj, ym=B.ym, cj=B.cj, cm=B.cm, n=B.n)
    del A, DFw
