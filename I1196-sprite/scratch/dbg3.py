import sys, numpy as np
sys.path.insert(0, '/home/sprite/out1196/scripts')
import disc as Dc, states as St, analysis as An
S = St.load('D3.05'); nd = St.node_at(S, 0.01); M = S['M']; om = 2*np.pi/S['Delta']
lam = 1.3e-4
def R(nd, K=300):
    P = Dc.coeffs(S['D'], S['Delta'], nd, K, lam)
    q = Dc.prony2(P[3], K//2, K); return q['R']*lam, q['phi']
print('baseline R, phi', R(nd), ' (R M om/g = %.1f)' % (R(nd)[0]*M*om/(nd['c'].min()-0.01)))
rng = np.random.default_rng(5)
for eps in (1e-14, 1e-12, 1e-10, 1e-8):
    ndn = dict(x=nd['x'], **{q: nd[q]*(1 + eps*rng.standard_normal(M)) for q in 'pmac'})
    r = R(ndn); print('noise %.0e relative: R %.4e phi %.3f  R M om/g %.1f' % (eps, r[0], r[1], r[0]*M*om/(nd['c'].min()-0.01)))
# cut the harmonics of p, m, a, c above H (keeping the grid M)
def cut(f, H, even):
    full = np.concatenate([f, f if even else -f]); F = np.fft.fft(full)
    h = np.abs(np.fft.fftfreq(len(full), 1/len(full))); F[h > H] = 0
    return np.fft.ifft(F).real[:M]
for H in (300, 200, 100, 60, 40):
    ndc = dict(x=nd['x'], p=cut(nd['p'], H, False), m=cut(nd['m'], H, False), a=cut(nd['a'], H, True), c=cut(nd['c'], H, True))
    r = R(ndc); print('harmonics cut above %3d: R %.4e phi %.3f  R M om/g %.1f' % (H, r[0], r[1], r[0]*M*om/(nd['c'].min()-0.01)))
