import sys, time, json
sys.path.insert(0, '/Users/nathan/Source/choptuik-1128m/solver/factored_s')
import numpy as np, join2_mp as jm, join2_band as jb
from gmpy2 import mpfr
jm.setprec(420)
R = '/Users/nathan/Source/out-1128m/raw/I1128-band-sprite/'
for f in sys.argv[1:]:
    r = json.load(open(R + f))
    z = np.array([mpfr(x) for x in r['z']], dtype=object)
    M, D = r['M'], r['D']
    Jn = jm.Join(D, M, xl='0.7', ks=r['ks'], K=r['K'], a=0)
    t = time.time(); F, _ = Jn.rows(z, jac=False); t1 = time.time() - t
    t = time.time(); F, J = Jn.rows(z); t2 = time.time() - t
    print(f, 'ks', r['ks'], 'F %.1fs J %.1fs' % (t1, t2), 'maxF %.3e' % jm.maxabs(F), 'tails', ['%.1e' % max(Jn.last[k]) for k in ('tail', 'tailc')], flush=True)
