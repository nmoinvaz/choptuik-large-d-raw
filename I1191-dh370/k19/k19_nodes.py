"""k19_nodes.py: sigma_k of the scan41J1250 nodes against the 960-bit scan39J1000 nodes at k = 1..6, with the plateau errors."""
import os, sys
import mpmath as mp
sys.path.insert(0, '/home/nathan/Source/choptuik-1191/solver/inner_amp')
sys.argv = ['x']
import planted_k19 as P
import planted_k14 as K14
mp.mp.dps = 60
old = P.load_real(P.SCAN19, '*_p960.json')
new = K14.raw_scan(sys.argv_nodes if hasattr(sys, 'argv_nodes') else os.path.expanduser('~/Source/i1185-dh370-work/k19real/data/scan41J1250'), '*.json')
for w in sorted(old):
    so, eo = old[w]
    sn = K14.sigmas(new[w])
    print(f'wf {w}: new J {new[w]["J"]} prec {new[w]["prec"]}; old err kept in file')
    for k in range(1, 8):
        d = abs(sn[k] - so[k])
        print('  k %d  |new-old| %.3e   |sigma| %.3e   rel %.3e   old plateau err %.3e   new err (file) %s' % (k, float(d), float(abs(so[k])), float(d / abs(so[k])), float(eo[k]), mp.nstr(mp.mpf(new[w]['sigma_err'][k]), 4)))
