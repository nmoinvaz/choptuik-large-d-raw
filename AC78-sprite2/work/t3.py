import sys, time; sys.path.insert(0, '/home/sprite/wac78/solver/matter')
from fluid_css_core import *
p = Par(arb(1)/3)
for zs in (0.3, 0.4, 0.5):
  for which in (0, 1):
    t0 = time.time()
    try:
        r = trajectory_defect(zs, which, 1e-3, p)
        print(zs, which, 'd=%s' % r['d'].str(6), 'R0=%s' % r['R0'].str(8), 'steps', r['steps'], 'dl', r['dl'].str(6), 'time %.1f' % (time.time()-t0), flush=True)
    except Exception as e:
        print(zs, which, 'ERR', repr(e)[:100], 'time %.1f' % (time.time()-t0), flush=True)
