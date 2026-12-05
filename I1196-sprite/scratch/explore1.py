import sys, time, numpy as np, json
sys.path.insert(0, '/home/sprite/out1196/scripts')
import disc as Dc
L = Dc.L
path = sys.argv[1]; xa = float(sys.argv[2]); lam = float(sys.argv[3]); K = int(sys.argv[4])
S = L.load(path)
nd = [n for n in S['nodes'] if abs(n['x'] - xa) < 1e-12][0]
om = 2*np.pi/S['Delta']
print('D', S['D'], 'M', S['M'], 'omega', om, 'min c-x at node', nd['c'].min() - xa)
t = time.time()
P = Dc.coeffs(S['D'], S['Delta'], nd, K, lam)
print('coeffs time %.1fs' % (time.time() - t))
r = Dc.radii(P)
for k, v in r.items():
    print(k, {a: (b if not isinstance(b, list) else [float('%.4g' % x) for x in b]) for a, b in v.items()})
N = [np.max(np.abs(Y), axis=1) for Y in P]
print('norm at k=0,10,50,100,K:', [float('%.3g' % N[3][k]) for k in (0, 10, 50, 100, K)])
sf = Dc.sign_fraction(P[3], K//2, K)
print('sign fraction (c):', sf[0])
for nm, Y in zip('pmac', P):
    print(nm, 'prony2', Dc.prony2(Y, K//2, K))
