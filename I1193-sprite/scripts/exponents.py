import json, glob, numpy as np
R = '/home/sprite/out1193/results/e2/'
rows = {}
for f in glob.glob(R + '*.json'):
    r = json.load(open(f))
    D = round(r['D'], 5)
    if r['M'] >= rows.get(D, {'M': 0})['M']:
        rows[D] = r
Ds = sorted(rows, reverse=True)
eps = np.array([rows[D]['eps'] for D in Ds])
def col(k): return np.array([rows[D][k] if rows[D][k] is not None else np.nan for D in Ds], float)
Q = dict(Bmin=col('Bmin'), Bh_min=col('Bh_min'), Bh_max=col('Bh_max'), c0_min=col('c0_min'), c0_max=col('c0_max'), x_v=col('valley_x'), gap=col('valley_gap_grid'), x_Bmin=col('Bmin_x'), qS=col('qS_max'), pm=col('pm_max'))
print('D grid:', ' '.join('%g' % D for D in Ds))
print('\nlocal exponent d ln Q / d ln eps between neighbouring D (selected pairs):')
pairs = [(4.0, 3.7), (3.7, 3.5), (3.5, 3.3), (3.3, 3.2), (3.2, 3.1), (3.1, 3.05), (3.05, 3.04)]
names = ['Bmin', 'Bh_min', 'c0_min', 'c0_max', 'x_v', 'x_Bmin', 'qS', 'pm']
print('%-12s' % 'pair' + ''.join('%9s' % n for n in names))
for a, b in pairs:
    ia, ib = Ds.index(round(a, 5)), Ds.index(round(b, 5))
    out = []
    for n in names:
        qa, qb = Q[n][ia], Q[n][ib]
        out.append('%9.3f' % (np.log(qa / qb) / np.log(eps[ia] / eps[ib])) if np.isfinite(qa) and np.isfinite(qb) and qa > 0 and qb > 0 else '%9s' % 'n/m')
    print('%-12s' % ('%g->%g' % (a, b)) + ''.join(out))
print('\nB_min/eps, B_h(min)/eps, B_h(max)/eps, x_v/eps, eps*qS_max, x_v - 0.125 eps:')
for D in Ds:
    r = rows[D]
    print('D %.5f eps %.5f  Bmin/eps %.4f  Bh_min/eps %.3f Bh_max/eps %.3f  x_v/eps %s  eps*qS %.3f  c0min/eps %.3f c0max/eps %.3f' % (D, r['eps'], r['Bmin_over_eps'], r['Bh_min_over_eps'], r['Bh_max_over_eps'],
          ('%.4f' % (r['valley_x'] / r['eps'])) if r['valley_x'] else 'n/m', r['eps'] * r['qS_max'], r['c0_min_over_eps'], r['c0_max_over_eps']))
# global power-law fits for eps <= 0.2
m = (eps <= 0.21) & (eps >= 0.039)
print('\npower-law fits Q = A eps^p on eps in [0.04, 0.2] (%d points); p, and the maximum residual of ln Q:' % m.sum())
for n in ['Bmin', 'Bh_min', 'c0_min', 'c0_max', 'qS', 'pm']:
    y = np.log(Q[n][m]); x = np.log(eps[m]); ok = np.isfinite(y)
    p = np.polyfit(x[ok], y[ok], 1); res = np.max(np.abs(y[ok] - np.polyval(p, x[ok])))
    print('  %-7s p = %.3f  A = %.4g  max |ln residual| %.3f' % (n, p[0], np.exp(p[1]), res))
# valley position: linear fit in eps on the six points nearest closing, and over eps >= 0.5
m2 = (eps <= 0.0625) & np.isfinite(Q['x_v'])
p2 = np.polyfit(eps[m2], Q['x_v'][m2], 1)
print('\nvalley x_v linear in eps on eps in [%.4f, %.4f] (%d pts): x_v = %.5f + %.4f eps ; at eps -> 0: %.5f (an extrapolation)' % (eps[m2].min(), eps[m2].max(), m2.sum(), p2[1], p2[0], p2[1]))
m3 = (eps >= 0.5)
print('x_v / eps for eps >= 0.5: %s' % ' '.join('%.4f' % (Q['x_v'][i] / eps[i]) for i in np.where(m3)[0]))
