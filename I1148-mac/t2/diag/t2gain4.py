import sys, time
sys.path.insert(0, "/Users/nathan/Source/choptuik-1148/hp/trackb2")
import mpmath as mp
from flint import acb, arb, ctx
import path as PA, t2_source as T
ctx.prec = 282; mp.mp.dps = 30
S = T.make_source(arb)
for D, M in ((4000, 8),):
    rc = 0.7 * (D - 2) / 998
    n = arb(D - 2)
    th = [arb.pi() * i / M for i in range(M)]
    P = [S["P"](arb(0), t, n) for t in th]; c0 = [S["c0"](arb(0), t, n) for t in th]
    x0 = (n * arb("0.04")).sqrt()
    ex = [S["p"](acb(x0), th[i], n) for i in range(M)] + [S["m"](acb(x0), th[i], n) for i in range(M)]
    d = "1e-24"
    m = PA.FormS(n, arb("1.645") + arb(d), M, P, c0, src=S)
    t = time.time()
    y, st, _ = PA.run(m, x0, 5 * arb.pi() / 8, sign=1, rc=rc, k=20, eta=0.15, K0=80)
    du = [float((y[i] + y[M + i] - ex[i] - ex[M + i]).imag.mid()) / float(d) for i in range(M)]
    thm = [mp.pi * i / M for i in range(M)]
    harm = []
    for h in range(1, M, 2):
        a = 2 * sum(du[i] * mp.cos(h * thm[i]) for i in range(M)) / M
        b = 2 * sum(du[i] * mp.sin(h * thm[i]) for i in range(M)) / M
        harm.append("%d: %.2e" % (h, float(mp.sqrt(a * a + b * b))))
    print("D %d M %d: d Im u(x0)/dDelta by harmonic  %s   (%.0f s)" % (D, M, ", ".join(harm), time.time() - t))
    sys.stdout.flush()
