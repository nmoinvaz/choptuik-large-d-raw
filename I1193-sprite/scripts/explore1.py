import sys, json, numpy as np
sys.path.insert(0, '/home/sprite/w1193/solver/factored')
from fseries_s import FactoredS
path = sys.argv[1]; kc = int(sys.argv[2])
z = np.load(path, allow_pickle=False); meta = json.loads(str(z['meta']))
M = meta['M']; K = len(meta['nodes']); zz = z['zh'] + z['zl']; D = meta['D']
p1 = zz[:M]; c0 = zz[M:2*M]; off = lambda b: 2*M + 4*M*b
mh = zz[off(K):off(K)+M]; Delta = zz[-1]; om = 2*np.pi/Delta
print('D', D, 'M', M, 'Delta', Delta, 'c0 range', c0.min(), c0.max(), 'p1 max', abs(p1).max())
fc = FactoredS(D, M, kc=kc, zK=1e-4)
with np.errstate(all='ignore'):
    ce = fc.centre(p1, c0, om)
U, V, c, X = ce['series']
for nm, Y in (('U', U), ('V', V), ('c', c), ('X', X)):
    nrm = np.abs(Y).max(axis=1)
    r = nrm[1:]/nrm[:-1]
    print(nm, 'norm at k=10,20,..:', ' '.join('%.2e' % nrm[k] for k in range(10, kc+1, 10)))
    print('  ratio  at k=10,20,..:', ' '.join('%.3g' % r[k-1] for k in range(10, kc+1, 10)))
