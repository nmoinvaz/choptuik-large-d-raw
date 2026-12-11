# scratch diagnostic (not part of the repository): how many points does dd_fits_mp.clean drop at noise 1e-16 and 1e-12?
import sys
sys.path.insert(0, '/home/sprite/wac19/solver/harmony/magnetism')
import mpmath as mp
import ym_largeD as Y
mp.mp.dps = 100
ds = list(range(11, 1002, 2))
for sig in ('1e-16', '1e-12'):
    mp.mp.dps = 100
    pts = Y.data(1, ds, mp.mpf(sig))
    mp.mp.dps = 60
    kept = Y.FM.clean(pts, ds, verbose=False)
    print(f'noise {sig}: {len(ds)} points, clean() keeps {len(kept)} and drops {len(ds) - len(kept)}')
