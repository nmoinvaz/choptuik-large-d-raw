"""Analysis of the continuation grid and the eigenvalues. Fits go through solver/proof/la.py (la.polyfit).
 (1) D(u) -> 10 : D = Dinf - C/(u - u0)^2 fitted on windows of the grid (3 parameters by a scan in u0 and a linear fit in 1/(u-u0)^2)
 (2) Theta = omega_x(D) u / 2 -> pi/2 : omega_x = sqrt((D-2)(10-D))/2 (exponent of the linearization about 2/x^2 at small x), linear in omega
 (3) lambda_3(D) near 10: polynomial in delta = 10 - D, constant term free: lambda_3(10) and the root"""
import sys, json, math, os
import numpy as np
sys.path.insert(0, os.path.expanduser('~/wac23c/solver/proof'))
import la
from flint import arb, ctx
ctx.prec = 200
O = os.path.expanduser('~/outac23c')
g = [json.loads(l) for l in open(O + '/grid_p2.jsonl')]
for l in open(O + '/atD_p2.jsonl'):          # the fixed-D rows join the (u, D) data
    r = json.loads(l)
    if float(r['D']) > 9.97 and float(arb(r['u'])) > 20:
        g.append(dict(u=float(arb(r['u'])), D=r['D'], A=r['A_full'], dDdu='1'))
g.sort(key=lambda r: r['u'])
u = np.array([r['u'] for r in g]); D = np.array([float(arb(r['D'])) for r in g])
delta = np.array([float(10 - arb(r['D'])) for r in g])      # 10 - D exactly rounded once
print('grid rows', len(g), 'u from %.3f to %.3f, D from %.9f to %.9f, 10 - D from %.3e to %.3e' % (u[0], u[-1], D[0], D[-1], delta[0], delta[-1]))
# (1)
print('\n(1) 10 - D = C/(u - u0)^2 + e: fit on u >= umin; 1/sqrt(10 - D) is linear in u if Dinf = 10')
for umin in (9.5, 12, 15, 20, 24):
    m = u >= umin
    if m.sum() < 4: continue
    # y = 1/sqrt(10-D) = (u - u0)/sqrt(C): a line in u; Dinf free instead: scan
    best = None
    for Dinf in np.linspace(9.99, 10.01, 2001) if umin >= 20 else np.linspace(9.98, 10.02, 4001):
        y = 1/np.sqrt(Dinf - D[m]) if np.all(Dinf - D[m] > 0) else None
        if y is None: continue
        c = la.polyfit(u[m], y, 1)
        r = y - (c[0]*u[m] + c[1])
        s = float(np.sqrt(np.mean(r**2)))
        if best is None or s < best[0]: best = (s, Dinf, c)
    s, Dinf, c = best
    print('  u >= %5.1f (%2d rows): best Dinf = %.5f, C = %.4f, u0 = %.3f, rms residual of 1/sqrt = %.2e' % (umin, m.sum(), Dinf, 1/c[0]**2, -c[1]/c[0], s))
print('  line with Dinf = 10 fixed:')
for umin in (9.5, 15, 20, 24):
    m = u >= umin
    if m.sum() < 3: continue
    y = 1/np.sqrt(delta[m]); c = la.polyfit(u[m], y, 1); r = y - (c[0]*u[m] + c[1])
    print('  u >= %5.1f (%2d rows): 1/sqrt(10 - D) = %.5f u + %.5f, C = %.4f, u0 = %.3f, max resid %.2e' % (umin, m.sum(), c[0], c[1], 1/c[0]**2, -c[1]/c[0], np.max(np.abs(r))))
# (2)
om = 0.5*np.sqrt((D - 2)*delta); Th = om*u/2
print('\n(2) Theta = omega_x u / 2 against omega_x (pi/2 = %.6f)' % (math.pi/2))
for umin in (12, 15, 20, 24):
    m = u >= umin
    if m.sum() < 4: continue
    for deg in (1, 2):
        c = la.polyfit(om[m], Th[m], deg)
        print('  u >= %4.1f deg %d: intercept Theta(omega -> 0) = %.5f, coefficients %s' % (umin, deg, c[-1], ' '.join('%.4f' % v for v in c)))
# dD/du law
dDdu = np.array([float(arb(r['dDdu'])) for r in g])
mask_d = np.array([r['dDdu'] != '1' for r in g])
print('\n(3) dD/du along the grid: u, dD/du, dD/du * (u - 5)^3:')
for i in [j for j in range(0, len(g), max(1, len(g)//12)) if mask_d[j]]:
    print('  u %7.3f  D %.8f  dD/du %.5e  *(u-5)^3 = %.4f' % (u[i], D[i], dDdu[i], dDdu[i]*(u[i] - 5)**3))
print('  all grid dD/du > 0:', bool(np.all(dDdu[mask_d] > 0)), ' min = %.3e' % dDdu[mask_d].min(), ' D increasing with u over all %d rows (grid and fixed-D):' % len(g), bool(np.all(np.diff(D) > 0)))
# eigenvalue
E = [json.loads(l) for l in open(O + '/eig2/eig_runs.jsonl') if '"nodes"' in l]
E = {r['D']: r for r in E}
if len(E) < 6:
    E = {r['D']: r for r in (json.loads(l) for l in open(O + '/eig/eig_runs.jsonl') if '"nodes"' in l)}
Dl = np.array(sorted(float(k) for k in E)); lam3 = np.array([[z for z in E[('%g' % d)]['real_zeros'] if z < 0.5][0] for d in Dl])
dl = 10 - Dl
print('\nlambda_3(D):')
for d, l in zip(Dl, lam3): print('  D %.4f  lambda_3 %.12f  lambda_3/(10-D) %.6f' % (d, l, l/(10 - d)))
print('\n(4) lambda_3 = c0 + c1 d + c2 d^2 + ... , d = 10 - D, polynomial fits on all D >= Dmin (la.polyfit); root of the polynomial nearest D = 10')
for Dmin in (9.75, 9.85, 9.9):
    m = Dl >= Dmin - 1e-9
    for deg in (2, 3, 4):
        if m.sum() <= deg + 1: continue
        c = la.polyfit(dl[m], lam3[m], deg)
        rt = np.roots(c)
        rr = sorted([r.real for r in rt if abs(r.imag) < 1e-12 and abs(r.real) < 0.3], key=abs)
        print('  D >= %.2f (%d pts) deg %d: lambda_3(10) = %.3e, slope at 10: %.5f, real roots d in |d|<0.3: %s -> D = %s' % (
            Dmin, m.sum(), deg, c[-1], -c[-2], ['%.4f' % r for r in rr], ['%.5f' % (10 - r) for r in rr]))
print('\n(5) lambda_3 * (u - 5)^2 along the rows where both exist:')
for d, l in zip(Dl, lam3):
    i = int(np.argmin(np.abs(D - d)))
    if abs(D[i] - d) < 5e-3: print('  D %.4f  nearest grid u %.3f  lambda_3 (u-5)^2 = %.4f' % (d, u[i], l*(u[i] - 5)**2))
