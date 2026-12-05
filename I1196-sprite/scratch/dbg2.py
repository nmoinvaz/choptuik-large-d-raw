import sys, numpy as np
sys.path.insert(0, '/home/sprite/out1196/scripts')
import disc as Dc, states as St, analysis as An
S = St.load('D4'); nd = St.node_at(S, 0.01); L = Dc.L
lam = 1e-2; K = 200
LD = np.longdouble
import json
z = np.load(St.STATES['D4'][0], allow_pickle=False); meta = json.loads(str(z['meta'])); M = meta['M']
b = [i for i, x in enumerate(meta['nodes']) if abs(x - 0.01) < 1e-12][0]; o = 2*M + 4*M*b
zz = z['zh'].astype(LD) + z['zl'].astype(LD)
ndl = dict(x=0.01, **{q: zz[o + i*M:o + (i+1)*M] for i, q in enumerate('pmac')})
P64 = Dc.coeffs(S['D'], S['Delta'], nd, K, lam)
PL = [x.astype(np.float64) for x in Dc.coeffs(S['D'], S['Delta'], ndl, K, lam, dtype=LD)]
for lab, P in (('f64', P64), ('ld+dd data', PL)):
    N = np.max(np.vstack([np.max(np.abs(Y), axis=1) for Y in P]), axis=0)
    r = np.sqrt(N[2:] / N[:-2])
    print(lab, 'scaled radius 1/r2 at k=', [(k, round(1/r[k-2], 3)) for k in (6, 10, 14, 18, 22, 26, 30, 40, 50, 60, 80, 100, 150, 200)])
    print('   N_k', ['%.1e' % N[k] for k in (0, 6, 10, 20, 30, 40, 60, 100, 200)])
