import sys, time, numpy as np
sys.path.insert(0, '/home/sprite/out1196/scripts')
import disc as Dc
L = Dc.L
path = sys.argv[1]; xa = float(sys.argv[2]); lam = float(sys.argv[3]); K = int(sys.argv[4])
S = L.load(path)
nd = [n for n in S['nodes'] if abs(n['x'] - xa) < 1e-12][0]
t = time.time()
P = Dc.coeffs(S['D'], S['Delta'], nd, K, lam)
print('time %.1f' % (time.time() - t))
N = np.max(np.vstack([np.max(np.abs(Y), axis=1) for Y in P]), axis=0)
r2 = np.sqrt(N[2:] / N[:-2])
for k in list(range(4, 40, 4)) + list(range(40, K + 1, 20)):
    print(k, '%.3e' % N[k], 'r2 %.4f' % r2[k - 2], 'scaled radius %.4f' % (1 / r2[k - 2]), 'R = %.3e' % (lam / r2[k - 2]))
for klo in (K//3, K//2, 2*K//3):
    e = L.est_radius(N, klo)
    print('klo', klo, 'ds R = %.4e' % (e['ds'] * lam), 'ls3 %.4e' % (e['ls3'] * lam), 'g', e['g_ds'], e['g_ls3'])
