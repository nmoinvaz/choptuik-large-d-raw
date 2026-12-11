import sys, mpmath as mp
sys.path.insert(0, '/home/sprite/wac22c/solver/harmony/brownian')
import flint
from flint import acb, ctx
import large_d_hierarchy as H
ctx.prec = 1100
K = 6
z = acb(sys.argv[1]) if len(sys.argv) > 1 else acb(3)
zr = mp.mpf(sys.argv[1]) if len(sys.argv) > 1 else mp.mpf(3)
sigma, alphas, L = H.hierarchy(z, K, 1200)
mp.mp.dps = 220
lz = mp.log(zr)
for k in range(1, K + 1):
    v = mp.mpf(alphas[k].real.str(230, radius=False))
    basis = [lz**j for j in range(k + 1)]
    rel = mp.pslq([v] + basis, maxcoeff=10**30, maxsteps=10**6)
    print('alpha_%d(z=%s) = %s ; PSLQ with 1..ln^%d z:' % (k, sys.argv[1] if len(sys.argv) > 1 else 3, mp.nstr(v, 25), k), rel)
