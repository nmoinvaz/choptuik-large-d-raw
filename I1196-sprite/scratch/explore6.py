import sys, time, json, numpy as np
sys.path.insert(0, '/home/sprite/out1196/scripts')
import disc as Dc
L = Dc.L
path = sys.argv[1]; xa = float(sys.argv[2]); lam = float(sys.argv[3]); K = int(sys.argv[4])
S = L.load(path)
nd = [n for n in S['nodes'] if abs(n['x'] - xa) < 1e-12][0]
z = np.load(path, allow_pickle=False); meta = json.loads(str(z['meta'])); M = meta['M']; Kn = len(meta['nodes'])
b = [i for i, x in enumerate(meta['nodes']) if abs(x - xa) < 1e-12][0]
o = 2*M + 4*M*b
LD = np.longdouble
zz = z['zh'].astype(LD) + z['zl'].astype(LD)
ndl = dict(x=xa, **{q: zz[o + i*M:o + (i+1)*M] for i, q in enumerate('pmac')})
def R(P):
    N = np.max(np.vstack([np.max(np.abs(Y), axis=1) for Y in P]), axis=0)
    ds = [L.est_radius(N, klo)['ds'] * lam for klo in (K//3, K//2, 2*K//3)]
    return 'DS windows ' + ' '.join('%.4e' % v for v in ds) + ' | prony c %.4e p %.4e' % (Dc.prony2(P[3], K//2, K)['R']*lam, Dc.prony2(P[0], K//2, K)['R']*lam)
P_ld_ld = [x.astype(np.float64) for x in Dc.coeffs(S['D'], S['Delta'], ndl, K, lam, dtype=LD)]
ndl64 = {k: (np.asarray(v, LD) if isinstance(v, np.ndarray) else v) for k, v in nd.items()}
P_ld_64 = [x.astype(np.float64) for x in Dc.coeffs(S['D'], S['Delta'], ndl64, K, lam, dtype=LD)]
print('longdouble arithmetic, dd data   :', R(P_ld_ld))
print('longdouble arithmetic, f64 data  :', R(P_ld_64))
for nm, a, bb in zip('pmac', P_ld_ld, P_ld_64):
    rel = np.max(np.abs(a - bb), axis=1) / np.max(np.abs(a), axis=1)
    print(nm, 'rel diff (ld arith) between dd data and f64-rounded data, k=10,20,40,100,200,K:', ['%.1e' % rel[k] for k in (10, 20, 40, 100, 200, K) if k <= K])
rng = np.random.default_rng(1)
for seed in (1, 2):
    rng = np.random.default_rng(seed)
    ndn = dict(x=xa, **{q: nd[q] * (1 + 1e-16 * rng.standard_normal(M)) for q in 'pmac'})
    Pn = Dc.coeffs(S['D'], S['Delta'], ndn, K, lam)
    print('f64, data noise 1e-16 seed', seed, ':', R(Pn))
print('f64 data, f64 arithmetic          :', R(Dc.coeffs(S['D'], S['Delta'], nd, K, lam)))
