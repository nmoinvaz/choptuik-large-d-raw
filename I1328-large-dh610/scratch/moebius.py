"""The light cone's series at last node 0.7 in y = 1 - xi and in t = y / (1 + a z), z = xi: tails and cancellation.
moebius.py CONE_FILE [--mutate=a]: y = t (1 + a) / (1 + a t), coefficients carried over exactly in mpmath."""
import sys, numpy as np, mpmath as mp
mp.mp.dps = 80
f = open(sys.argv[1]); sig = mp.mpf(f.readline().split()[1])
c = {}
for l in f:
    w = l.split(); c[int(w[0]), int(w[1])] = [mp.mpf(float(w[2+2*j])) + mp.mpf(float(w[3+2*j])) for j in range((len(w)-2)//2)]
K = max(k for _, k in c); y0 = mp.mpf('0.3'); NF = 7; M = len(c[0, 0])
cols = range(0, M, 4)
# dominant singularity by the ratio of the coefficients of field 0: y* from a fit c_k ~ 2-term recurrence (complex pair)
for i in (0, 1, 5):
    s = []
    for j in cols:
        v = [c[i, k][j] / sig**k for k in range(K-3, K+1)]
        A = mp.matrix([[v[2], v[1]], [v[1], v[0]]]); r = mp.lu_solve(-A, mp.matrix([v[3], v[2]]))
        rt = mp.polyroots([1, r[0], r[1]], maxsteps=200, extraprec=200)
        s.append(' '.join(mp.nstr(1/x, 4) for x in rt))
    print('field', i, 'nearest y* by point:', '; '.join(s))
def tail(b, x, n): return max(abs(b[n]), abs(b[n-1]) / x * 1) * x**n if 0 else max(abs(b[n]) * x**n, abs(b[n-1]) * x**(n-1))
N = [30, 60, 90, 120, 150, min(200, K)]
rng = np.random.default_rng(1)
def table(a, noise=0):
    a = mp.mpf(a); t0 = y0 / (1 + a * (1 - y0)); out = {n: 0 for n in N}; big = 0
    for i in range(NF):
        for j in cols:
            v = [c[i, k][j] / sig**k * (1 + noise * mp.mpf(rng.normal())) for k in range(K+1)]
            if a == 0: b = v
            else:
                # Taylor of y^k in t: (1+a)^k t^k (1+at)^-k
                b = [mp.mpf(0)] * (N[-1] + 1); b[0] = v[0]
                for k in range(1, N[-1] + 1):
                    q = v[k] * (1 + a)**k
                    for m in range(k, N[-1] + 1):
                        b[m] += q; q *= -a * mp.mpf(m) / (m - k + 1)
            size = max(abs(b[n]) * t0**n for n in range(N[-1] + 1)); tot = abs(sum(b[n] * t0**n for n in range(N[-1], -1, -1)))
            big = max(big, size)
            for n in N: out[n] = max(out[n], tail(b, t0, n))
    print(f'a {float(a):5.2f} noise {float(noise):.0e} t(.7) {float(t0):.3f} largest term {mp.nstr(big,3)}  last terms', '  '.join(f'{n}: {mp.nstr(out[n],2)}' for n in N), flush=True)
for a in (0, -0.5, -0.25, 0.25, 0.5, 1, 2, 4): table(a)
for a in (-0.5, 0.5, 1): table(a, mp.mpf('1e-28'))
