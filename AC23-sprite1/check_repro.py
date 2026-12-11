"""Acceptance 1: the D = 3 profiles reproduce the pilot's z values (notes/HARMONY.md), at both precisions.
   python3 check_repro.py LOGFILE            exits 1 unless both precision lines match to 25 digits
   python3 check_repro.py --mutate           same solver with D in place of D+1 in the equation (sp_bvp2.MUT);
                                             the explicit z = 6 must then NOT be found (control; exit 0 if it fails to)
"""
import sys, re
sys.path.insert(0, '/home/sprite/wac23/solver/harmony/brownian')
STORED = ['6.000000000000000000000000', '1814.357885871210126270700', '167280.6751533805806219463']

if '--mutate' in sys.argv:
    import flint
    from flint import arb
    import sp_bvp2 as B
    B.MUT = True
    flint.ctx.prec = 110
    tol = arb(2)**(-110 + 20)
    P = B.Prob('3', '13', '2', 26)
    try:
        z, A = B.z_of_alpha(P, arb(2), arb('4'), arb('6.3'), tol)
        zs = z.str(25, radius=False)
    except Exception as ex:
        zs = 'exception %r' % ex
    print('mutated z (stored 6.000000000000000000000000):', zs)
    sys.exit(0 if zs[:26] != STORED[0] else 1)

bad = 0
n = 0
for line in open(sys.argv[1]):
    m = re.match(r'prec (\d+) X (\S+): z = (.*)$', line.strip())
    if not m:
        continue
    n += 1
    got = [s.strip() for s in m.group(3).split(',')]
    for g, s in zip(got, STORED):
        ok = g == s
        bad += not ok
        print('prec', m.group(1), 'z', g, 'stored', s, 'MATCH' if ok else 'DIFFERS')
print('lines checked', n, 'mismatches', bad)
sys.exit(0 if (n == 2 and bad == 0) else 1)
