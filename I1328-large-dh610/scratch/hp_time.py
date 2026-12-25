"""Seconds of one double-double and one quad-double Newton step (exact Jacobian and solve) of form A at M 32, 4 threads,
at stored states resampled to M 32. python3 hp_time.py STATE.npz..."""
import resource, sys, time
import numpy as np
sys.path.insert(0, '/home/nathan/Source/choptuik-1328d/hp')
import highm_check as h
for p in sys.argv[1:]:
    zh, zl, m = h.load(p)
    print(p, 'D', m['D'], 'M', m['M'], 'nodes', len(m['nodes']), 'kt kc ks', m['kt'], m['kc'], m['ks'], flush=True)
    if '--load' in sys.argv: continue
    s, zh, zl, m = h.solver_at(32, 4, p)
    z = np.zeros_like(zh)
    t = time.time(); s.jacobian(zh, zl); a = time.time() - t
    t = time.time(); r = s.newton_q(zh, zl, z, z, 0); b = time.time() - t
    print('  unknowns %d, dd Jacobian %.1f s, qd Newton step %.1f s, peak %.0f MB' % (len(zh), a, b, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024), flush=True)
