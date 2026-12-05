import sys, numpy as np
sys.path.insert(0, '/home/sprite/out1196/scripts')
import disc as Dc, states as St, analysis as An
S = St.load('D4'); nd = St.march_to(S, 0.005, base=0.01)
print('gap', St.gap(nd), 'omega', 2*np.pi/S['Delta'])
# check the march: round-trip back to 0.01
for lam in (1e-3, 3e-3, 1e-2):
    P = Dc.coeffs(S['D'], S['Delta'], nd, 150, lam)
    N = np.max(np.vstack([np.max(np.abs(Y), axis=1) for Y in P]), axis=0)
    print('lam', lam, 'finite', np.isfinite(N).all(), 'N at 0,10,30,60,100,150', ['%.2e' % N[k] for k in (0,10,30,60,100,150)])
    print('  prony c', Dc.prony2(P[3], 75, 150))
