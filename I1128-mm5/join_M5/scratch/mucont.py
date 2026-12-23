import json, sys, time
sys.path.insert(0, "/Users/nathan/Source/choptuik-1128m/solver/factored_s")
import numpy as np, gmpy2
from gmpy2 import mpfr
import join2_mp as jm
import join2_m5 as m5
ck, D, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
jm.setprec(200)
S = m5.Couple(D, 3, 5, 300)
c = json.load(open(ck))
a = np.array([mpfr(x) for x in c["a"]], dtype=object)
v = np.array([mpfr(x) for x in c["v"]], dtype=object)
mu = mpfr(c["e"]) - 1
norm = lambda x: gmpy2.sqrt(sum(t * t for t in x))
t0 = time.time()

def newton(a, mu, its=40):
    prev = None
    for i in range(its):
        H, Ha, _ = S.coupled(a, mpfr(1), True)
        r = H + mu * v
        n = norm(r)
        print("    mu %.3e it %d |r| %.3e Delta %s  %.0f s" % (mu, i, n, m5.st(a[S.nlo - 1], 18), time.time() - t0), flush=True)
        if n < mpfr("1e-40"):
            return a, Ha, True, i
        if n > mpfr("0.1"):
            break
        prev = n
        a = a - jm.solve_mat(Ha, r[:, None])[:, 0]
    return a, Ha, False, i

a, Ha, ok, _ = newton(a, mu)
if not ok:
    sys.exit("start did not converge")
target, step = mpfr(0), -mu
while True:
    m2 = mu + step
    ap = a - jm.solve_mat(Ha, v[:, None])[:, 0] * step
    a2, Ha2, ok, i = newton(ap, m2)
    if not ok:
        step = step / 2
        print("  halved: step %.2e" % step, flush=True)
        if abs(step) < abs(mpfr(c["e"]) - 1) / 1000:
            break
        continue
    a, Ha, mu = a2, Ha2, m2
    sv, _, _ = jm.svd(Ha)
    print("  at mu %.4e Delta %s sigma_min %.4e" % (mu, m5.st(a[S.nlo - 1], 30), float(sv[len(sv) - 1])), flush=True)
    json.dump(dict(a=[m5.st(x, 60) for x in a], v=c["v"], e=m5.st(1 + mu, 60), D=D), open(out, "w"))
    if mu == 0:
        print("REACHED mu = 0", flush=True)
        break
    step = -mu if i <= 3 else max(-mu, step, key=lambda s: -abs(s))
