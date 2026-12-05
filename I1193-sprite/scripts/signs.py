"""Sign pattern of the centre coefficients (E1): a singularity on the negative real z axis (imaginary x) makes every order alternate in sign."""
import sys, json, numpy as np
sys.path.insert(0, '/home/sprite/out1193/scripts'); sys.path.insert(0, '/home/sprite/w1193/solver/factored')
import e1lib as L
from fseries_s import FactoredS
for path in sys.argv[1:]:
    stem = path.split('/')[-1][:-4]
    S = L.load(path); D, M = S['D'], S['M']; om = 2 * np.pi / S['Delta']
    e1 = json.load(open('/home/sprite/out1193/results/e1_%s.json' % stem)); lam = e1['centre']['lam']
    with np.errstate(all='ignore'):
        ce = FactoredS(D, M, kc=200, zK=lam).centre(S['p1'], S['c0'], om, lam=lam)
    js = e1['centre']['theta_index_of_largest_terms']
    for nm, Y in zip('UVc', ce['series'][:3]):
        seg = Y[120:201]
        s = np.sign(seg[:, js]); alt = np.mean(s[1:] * s[:-1] < 0)
        big = np.abs(seg).max(axis=0) > 0.05 * np.abs(seg).max()
        altall = np.mean([np.mean(np.sign(seg[1:, j]) * np.sign(seg[:-1, j]) < 0) for j in np.where(big)[0]])
        print('D %.4f M %d %s: orders 121..200 change sign at theta index %d (largest terms) in a fraction %.2f of steps; over the %d theta points that carry terms above 5%% of the largest: %.2f' % (D, M, nm, js, alt, big.sum(), altall))
