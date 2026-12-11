import sys, json, time
sys.path.insert(0, '/home/sprite/wac78/solver/matter')
import numpy as np
import fluid_css_core as fc
from fluid_css_core import *
import fluid_css_modes as fm
from fluid_css_solve import make_par
sol = json.load(open(sys.argv[1]))
N = int(sys.argv[2])
za = sol['za']
p = make_par(sol['k'] if '/' in sol['k'] else sol['k'])
# recompute the trajectory for R0, xa, dl at the stored z_s
zs = arb(sol['zs'])
fc.TOL[0] = 26.0
r = trajectory_defect(zs, sol['which'], za, p)
print('check d', r['d'].str(5), 'R0', r['R0'].str(12), 'xs', (r['xa']*(-r['dl']).exp()).str(12), flush=True)
t0 = time.time()
kk = sol['k']
bg = fm.Background(float(kk) if False else p.k, zs, sol['which'], r['R0'], r['xa'], r['dl'], za)
print('background built %.1fs, xs=%.8f pieces=%d' % (time.time()-t0, bg.xs, len(bg.pieces)), flush=True)
t0 = time.time()
w, vr, xn, info = fm.eigenvalues(bg, N)
print('eig %.1fs' % (time.time()-t0), flush=True)
fin = [(abs(z), z, i) for i, z in enumerate(w) if np.isfinite(z) and abs(z) < 40]
fin.sort(key=lambda t: t[0])
for _, z, i in fin[:40]:
    y = vr[:, i]
    cres = fm.constraint_residual(bg, y.real if abs(z.imag) < 1e-9 else y, z.real if abs(z.imag) < 1e-9 else z, xn, info)
    print('kappa = %.10f %+.3gi   constraint resid/|y| = %.2e' % (z.real, z.imag, np.max(np.abs(cres))/np.max(np.abs(y))))
