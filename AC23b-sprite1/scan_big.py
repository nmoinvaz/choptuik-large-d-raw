import sys, time, numpy as np
sys.path.insert(0, '/home/sprite/wac23b/solver/harmony/brownian')
import ks_det as K
nm = sys.argv[1]; hi = float(sys.argv[2])
d = K.Det(K.load('/home/sprite/outac23b/tables/%s.json' % nm))
edges = [1.5, 50, 500, 5000, 50000, 500000]
for lo_, hi_ in zip(edges[:-1], edges[1:]):
    if lo_ >= hi: break
    hi_ = min(hi_, hi)
    n = 3000 if lo_ > 1.5 else 1000
    lam = np.geomspace(lo_, hi_, n)
    t = time.time(); M, L = d.parts(lam); dt = time.time() - t
    v = M.real
    ch = [(float(lam[i]), float(lam[i+1])) for i in range(n - 1) if v[i]*v[i+1] < 0]
    print(nm, '(%g, %g) %d pts nsub %d %.0fs  sign changes %s  max|Im M|/max|M| %.1e' % (lo_, hi_, n, d.nsub(lam), dt, ch, np.max(np.abs(M.imag))/np.max(np.abs(M))), flush=True)
