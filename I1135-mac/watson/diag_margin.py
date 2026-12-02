"""Diagnostic for check_watson.py's tightest part-3 margin (s = -0.5 + 0.7i, N = 3): d/pred - 1 against its
second-order prediction Re(L_5/L_4) eps, at eps = 0.005, 0.0025, 0.00125; and the first criterion's failure at
s = 1.3i, N = 4. Uses check_watson.py's definitions."""
import sys
import mpmath as mp
src = open("check_watson.py").read().split('print("1. the Laplace')[0]
sys.argv = sys.argv[:1]
exec(src)
X, s, N = mp.mpf("0.6"), mp.mpc("-0.5", "0.7"), 3
beta = (2 + s) / 2
Hm = taylor(lambda t: H(X, s, t), mp.mpf("0.4"), 60)
L = [2 * Hm[n] * mp.gamma(n + beta) for n in range(7)]
for eps in (mp.mpf("0.005"), mp.mpf("0.0025"), mp.mpf("0.00125")):
    c = (Iquad(X, s, eps) - series(Hm, beta, eps, N)) / mp.power(eps, N + beta)
    d = abs(c / L[N] - 1)
    pred = abs(L[N + 1] / L[N]) * eps
    print("eps %s: d/pred - 1 = %s; Re(L5/L4) eps = %s" % (mp.nstr(eps, 3), mp.nstr(d / pred - 1, 6),
                                                         mp.nstr((L[N + 2] / L[N + 1]).real * eps, 6)))

# The first criterion's failure (check_first.log): at s = 1.3i, N = 4, r = |c_N| is not monotone in eps while the
# complex deviation d = |c_N/L_N - 1| halves with eps.
s, N = mp.mpc(0, "1.3"), 4
beta = (2 + s) / 2
Hm = taylor(lambda t: H(X, s, t), mp.mpf("0.4"), 60)
L = [2 * Hm[n] * mp.gamma(n + beta) for n in range(7)]
print("s = 1.3i, N = 4: |L_4| = %s" % mp.nstr(abs(L[N]), 6))
for eps in (mp.mpf("0.02"), mp.mpf("0.01"), mp.mpf("0.005"), mp.mpf("0.0025")):
    c = (Iquad(X, s, eps) - series(Hm, beta, eps, N)) / mp.power(eps, N + beta)
    print("eps %s: r = %s, d = %s, next term %s" % (mp.nstr(eps, 3), mp.nstr(abs(c), 6), mp.nstr(abs(c / L[N] - 1), 4),
                                                    mp.nstr(abs(L[N + 1] / L[N]) * eps, 4)))
