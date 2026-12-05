import sys, numpy as np
sys.path.insert(0, '/home/sprite/out1193/scripts'); sys.path.insert(0, '/home/sprite/w1193/solver/factored')
from nodes_peek import load
from fseries import harmonics_odd
for path in sys.argv[1:]:
    s = load(path); M = s['M']; h = harmonics_odd(s['p1']); hm = harmonics_odd(s['mh'])
    print(path.split('/')[-1], 'M', M, 'nharm', len(h))
    ks = np.arange(len(h))
    nz = np.where(h > 1e-300)[0]
    print('  p1 odd harmonic amplitudes j=1,3,..: ', ' '.join('%.2e' % h[i] for i in range(0, min(len(h), 60), 6)))
    print('  last nonzero harmonic index (odd j = 2i+1):', 2*nz.max()+1 if len(nz) else None, ' amplitude at j=%d: %.2e' % (2*len(h)-1, h[-1]))
    # decay slope
    for lo, hi in ((11, 41), (21, 61), (41, 101)):
        i0, i1 = (lo-1)//2, (hi-1)//2
        if i1 < len(h) and np.all(h[i0:i1+1] > 1e-290):
            sl = np.polyfit(2*ks[i0:i1+1]+1, np.log(h[i0:i1+1]), 1)[0]
            print('  beta (slope of -ln|F_j| vs j) window j %d-%d: %.4f' % (lo, hi, -sl))
    print('  m_h amplitudes j=1,3,..: ', ' '.join('%.2e' % hm[i] for i in range(0, min(len(hm), 60), 6)))
