import sys; sys.path.insert(0,'solver/harmony/magnetism')
import mpmath as mp, wavemap_ss as w
N=1500
w.configure('3', 40, N)
a = mp.mpf('21.75741418187837883369727765489414698471872536096809144')
b = mp.mpf('-0.3056644114068017044322596126043921229565123056072015598')
c = w.b_to_c(b)
g, _ = w.cone_series(c, -b, N)
phi = [mp.mpf(0)] + [g[k] for k in range(1,N)]
for R in ('0.5','0.8','0.9','0.93','0.94','0.95','0.97'):
    R=mp.mpf(R)
    n=sum(abs(phi[k])*R**k for k in range(1,N))
    print('R',R,'||phi||',mp.nstr(n,6), 'tail beyond 1000:', mp.nstr(sum(abs(phi[k])*R**k for k in range(1000,N)),4))
