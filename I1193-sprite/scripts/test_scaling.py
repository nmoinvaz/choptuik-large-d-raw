import sys, json, importlib.util, numpy as np
sys.path.insert(0, '/home/sprite/w1193/solver/factored')
import fseries_s as new
spec = importlib.util.spec_from_file_location('fseries_s_orig', '/home/sprite/out1193/fseries_s.orig.py'); old = importlib.util.module_from_spec(spec); spec.loader.exec_module(old)
path = '/home/sprite/w1193/hp/data/lowD_states/d4hm_D4.0000_M96.npz'
z = np.load(path, allow_pickle=False); meta = json.loads(str(z['meta'])); M = meta['M']; zz = z['zh'] + z['zl']
D = meta['D']; p1 = zz[:M]; c0 = zz[M:2*M]; om = 2*np.pi/zz[-1]
kc = 45; zK = 1e-4
a = old.FactoredS(D, M, kc=kc, zK=zK).centre(p1, c0, om)
b = new.FactoredS(D, M, kc=kc, zK=zK).centre(p1, c0, om)
print('lam=1 bitwise identical:', all(np.array_equal(a[k], b[k]) for k in ('U', 'V', 'c', 'beta', 'alpha')))
for lam in (3e-4, 1e-2):
    s = new.FactoredS(D, M, kc=kc, zK=zK).centre(p1, c0, om, lam=lam)
    print('lam %g: rel diff of sums vs lam=1:' % lam, ' '.join('%s %.2e' % (k, np.abs(s[k]-a[k]).max()/np.abs(a[k]).max()) for k in ('U', 'V', 'c', 'beta')))
for mut in ('ccoef', 'noslave'):
    s = new.FactoredS(D, M, kc=kc, zK=zK, mutate=mut).centre(p1, c0, om)
    print('mutate', mut, 'rel diff of sums:', ' '.join('%s %.2e' % (k, np.abs(s[k]-a[k]).max()/np.abs(a[k]).max()) for k in ('U', 'V', 'c', 'beta')))
# horizon hcoef
mh = zz[2*M+4*M*len(meta['nodes']):][:M]
h0 = new.FactoredS(D, M, zK=0.49).horizon(2*mh, om); h1 = new.FactoredS(D, M, zK=0.49, mutate='hcoef').horizon(2*mh, om)
print('hcoef vs plain horizon at zK .49: U rel diff %.2e' % (np.abs(h0['U']-h1['U']).max()/np.abs(h0['U']).max()))
# horizon: default path bitwise identical to the original
ho_old = old.FactoredS(D, M, zK=0.49).horizon(2*mh, om); ho_new = new.FactoredS(D, M, zK=0.49).horizon(2*mh, om)
print('horizon default bitwise identical:', all(np.array_equal(ho_old[k], ho_new[k]) for k in ('U', 'V', 'c', 'beta')))
