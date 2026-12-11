# Locate the complex zeros of E_l in a rectangle of the upper half plane: E on a grid (step h), the winding of each grid cell from
# the phase steps around it (steps must stay below pi), then a complex secant refinement from each cell with winding != 0.
# usage: locate_zeros.py ELL RE0 RE1 IM0 IM1 H [K XI_M XI_C DELTA FRAC PREC]
import sys, json, math, cmath
sys.path.insert(0, '/home/sprite/wac75b/solver/harmony/implosion')
import euler_nonradial_checks as C, euler_nonradial_E as NE
from flint import arb, acb
import argparse
l = int(sys.argv[1]); re0, re1, im0, im1, h = [float(x) for x in sys.argv[2:7]]
extra = sys.argv[7:]
cfg = dict(K=60, xi_m='0.5', xi_c='0.2', delta='0.04', frac=0.2, prec=240)
if extra:
    cfg.update(K=int(extra[0]), xi_m=extra[1], xi_c=extra[2], delta=extra[3], frac=float(extra[4]), prec=int(extra[5]))
a = argparse.Namespace(S0_guess='auto', **cfg)
M, S, P = C.polars(a, '', [l]); R = P[l]
nx = int(round((re1 - re0) / h)); ny = int(round((im1 - im0) / h))
grid = {}
for i in range(nx + 1):
    for j in range(ny + 1):
        z = acb(arb(str(round(re0 + i * h, 10))), arb(str(round(im0 + j * h, 10))))
        e = R.E(z); u = e / abs(e)
        grid[(i, j)] = complex(float(u.real.mid()), float(u.imag.mid()))
def dphase(a, b):
    return cmath.phase(b / a)
cells = []; maxstep = 0
for i in range(nx):
    for j in range(ny):
        pts = [grid[(i, j)], grid[(i + 1, j)], grid[(i + 1, j + 1)], grid[(i, j + 1)], grid[(i, j)]]
        steps = [dphase(pts[k], pts[k + 1]) for k in range(4)]
        maxstep = max(maxstep, max(abs(s) for s in steps))
        w = sum(steps) / (2 * math.pi)
        if abs(w) > 0.5:
            cells.append((i, j, round(w)))
print(json.dumps({'ell': l, 'grid_step': h, 'max_phase_step': round(maxstep, 3), 'cells_with_winding': [(round(re0 + i * h, 4), round(im0 + j * h, 4), w) for i, j, w in cells]}), flush=True)
for i, j, w in cells:
    z0 = acb(arb(str(re0 + (i + 0.5) * h)), arb(str(im0 + (j + 0.5) * h))); z1 = z0 + acb('0.01', '0.01')
    f0 = R.E(z0); f1 = R.E(z1)
    for it in range(60):
        z2 = (z1 - f1 * (z1 - z0) / (f1 - f0)).mid()
        z0, f0 = z1, f1; z1 = z2; f1 = R.E(z1)
        if abs(z1 - z0) < arb('1e-22'):
            break
    print(json.dumps({'ell': l, 'cell': (round(re0 + i * h, 4), round(im0 + j * h, 4)), 'winding': w, 'root_re': z1.real.str(20, radius=False), 'root_im': z1.imag.str(20, radius=False), 'step_last': abs(z1 - z0).str(3, radius=False)}), flush=True)
