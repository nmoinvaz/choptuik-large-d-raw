import sys; sys.path.insert(0,'solver/harmony/magnetism')
import mpmath as mp, wavemap_ss as w
w.configure('3', 60, 600)
a = mp.mpf('21.75741418187837883369727765489414698471872536096809144')
b = mp.mpf('-0.3056644114068017044322596126043921229565123056072015598')
f = w.center_series(a, 600)
print('left  k, |f_k|^(-1/k):')
for k in (51, 101, 201, 301, 401, 501, 599):
    print(k, mp.nstr(abs(f[k])**(-mp.mpf(1)/k), 8))
c = w.b_to_c(b)
g, _ = w.cone_series(c, -b, 600)
print('right k, |g_k|^(-1/k):')
for k in (51, 101, 201, 301, 401, 501, 598):
    print(k, mp.nstr(abs(g[k])**(-mp.mpf(1)/k), 8), mp.nstr(g[k],5))
