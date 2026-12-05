import sys, time, numpy as np
sys.path.insert(0, '/home/sprite/out1196/scripts')
import disc as Dc
L = Dc.L
path = sys.argv[1]; xa = float(sys.argv[2]); lam = float(sys.argv[3]); K = int(sys.argv[4])
S = L.load(path)
nd = [n for n in S['nodes'] if abs(n['x'] - xa) < 1e-12][0]
M = S['M']; om = 2*np.pi/S['Delta']
P = Dc.coeffs(S['D'], S['Delta'], nd, K, lam)
# per-theta prony2 on c (even field) and p
def per_theta(Y, klo, khi):
    out = []
    for j in range(Y.shape[1]):
        w = Y[klo - 1:khi + 2, j]
        sc = np.max(np.abs(w))
        if sc == 0: out.append((np.nan, np.nan)); continue
        w = w / sc
        A = np.vstack([w[1:-1], -w[:-2]]).T
        (a, b), *_ = np.linalg.lstsq(A, w[2:], rcond=None)
        if b > 0 and a*a < 4*b: out.append((lam * b**-0.5, np.arccos(a/(2*np.sqrt(b)))))
        else: out.append((np.nan, np.nan))
    return np.array(out)
pt = per_theta(P[3], K//2, K)
th = np.pi*np.arange(M)/M
cx = nd['c'] - xa
Fh, fr = Dc.harmonics(nd['p'][None, :], even=False)
beta_p = Dc.decay_rate(Fh[0], fr)
Fc, fr = Dc.harmonics(nd['c'][None, :], even=True)
beta_c = Dc.decay_rate(Fc[0], fr)
print('beta node p %.4f c %.4f ; omega %.4f' % (beta_p, beta_c, om))
for j in list(range(0, M, 24)) + [int(np.argmin(cx))]:
    print('j %3d theta %.3f c-x %.4e  R_theta %.4e phi %.3f   pred beta_p*(c-x)/om %.4e' % (j, th[j], cx[j], pt[j,0], pt[j,1], beta_p*cx[j]/om))
jm = int(np.argmin(cx)); print('min c-x at j', jm, cx[jm], 'R at argmin', pt[jm], 'min R_theta', np.nanmin(pt[:,0]), 'at j', int(np.nanargmin(pt[:,0])))
print('ratio R/(beta_p g/om) at argmin', pt[jm,0]/(beta_p*cx[jm]/om))
