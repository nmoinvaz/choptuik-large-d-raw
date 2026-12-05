import sys, time, numpy as np
sys.path.insert(0, '/home/sprite/out1196/scripts')
import disc as Dc
L = Dc.L
path = sys.argv[1]; K = int(sys.argv[2])
S = L.load(path)
om = 2*np.pi/S['Delta']
for xa in [float(a) for a in sys.argv[3:]]:
    nd = [n for n in S['nodes'] if abs(n['x'] - xa) < 1e-12][0]
    g = nd['c'].min() - xa
    # first pass for lambda
    lam = 1e-4
    for it in range(2):
        P = Dc.coeffs(S['D'], S['Delta'], nd, 120, lam)
        pr = Dc.prony2(P[3], 60, 120)
        lam = pr['R'] * lam
    P = Dc.coeffs(S['D'], S['Delta'], nd, K, lam)
    # Hankel envelope: sup over theta and fields of y_k^2 - y_{k+1} y_{k-1}
    E = np.zeros(K - 1)
    for Y in P:
        h = Y[1:-1]**2 - Y[2:]*Y[:-2]
        E = np.maximum(E, np.max(h, axis=1))
    NE = np.sqrt(np.maximum(E, 1e-300))
    NE = np.concatenate([[NE[0]], NE, [NE[-1]]])[:K+1]  # pad
    N = np.max(np.vstack([np.max(np.abs(Y), axis=1) for Y in P]), axis=0)
    out = {}
    for lab, seq in (('supnorm', N), ('hankel', NE)):
        out[lab] = [L.est_radius(seq, klo)['ds'] * lam for klo in (K//3, K//2, 2*K//3)]
    pr = Dc.prony2(P[3], K//2, K); pp = Dc.prony2(P[0], K//2, K)
    print('xa %.4f g %.3e lam %.3e | DS sup windows %s | DS hankel windows %s | prony c R %.4e phi %.3f | prony p R %.4e phi %.3f | R*om/g %.3f' % (xa, g, lam, ['%.3e' % v for v in out['supnorm']], ['%.3e' % v for v in out['hankel']], pr['R']*lam, pr['phi'], pp['R']*lam, pp['phi'], pr['R']*lam*om/g))
