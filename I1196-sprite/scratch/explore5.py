import sys, time, numpy as np
sys.path.insert(0, '/home/sprite/out1196/scripts')
import disc as Dc
L = Dc.L
path = sys.argv[1]; xa = float(sys.argv[2]); lam = float(sys.argv[3]); K = int(sys.argv[4])
S = L.load(path)
nd = [n for n in S['nodes'] if abs(n['x'] - xa) < 1e-12][0]
t = time.time(); P64 = Dc.coeffs(S['D'], S['Delta'], nd, K, lam); t64 = time.time() - t
ndl = {k: (np.asarray(v, np.longdouble) if isinstance(v, np.ndarray) else v) for k, v in nd.items()}
t = time.time(); PL = Dc.coeffs(S['D'], S['Delta'], ndl, K, lam, dtype=np.longdouble); tl = time.time() - t
print('times f64 %.1fs longdouble %.1fs; eps longdouble %.2e' % (t64, tl, np.finfo(np.longdouble).eps))
for nm, a, b in zip('pmac', P64, PL):
    rel = np.max(np.abs(a - b.astype(np.float64)), axis=1) / np.max(np.abs(b.astype(np.float64)), axis=1)
    print(nm, 'relative difference f64 vs longdouble, sup over theta, at k=10,20,40,60,100,150,200,300:', ['%.1e' % rel[k] for k in (10, 20, 40, 60, 100, 150, 200, K) if k <= K])
for lab, P in (('f64', P64), ('longdouble', [x.astype(np.float64) for x in PL])):
    N = np.max(np.vstack([np.max(np.abs(Y), axis=1) for Y in P]), axis=0)
    print(lab, 'DS sup windows R', ['%.4e' % (L.est_radius(N, klo)['ds'] * lam) for klo in (K//3, K//2, 2*K//3)], 'prony c', '%.4e' % (Dc.prony2(P[3], K//2, K)['R'] * lam), 'prony c (2K/3..K)', '%.4e' % (Dc.prony2(P[3], 2*K//3, K)['R'] * lam))
