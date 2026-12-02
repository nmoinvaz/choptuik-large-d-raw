import sys, time
sys.path.insert(0, "/Users/nathan/Source/choptuik-1148/hp/trackb2")
from flint import acb, arb, ctx
import path as PA, t2_source as T
ctx.prec = 282
S = T.make_source(arb)
n = arb(998); M = 8
th = [arb.pi() * i / M for i in range(M)]
P = [S["P"](arb(0), t, n) for t in th]; c0 = [S["c0"](arb(0), t, n) for t in th]
x0 = (n * arb("0.04")).sqrt()
ex = [S["p"](acb(x0), th[i], n) for i in range(M)] + [S["m"](acb(x0), th[i], n) for i in range(M)]
for d in sys.argv[1:]:
    m = PA.FormS(n, arb("1.645") + arb(d), M, P, c0, src=S)
    t = time.time()
    y, st, _ = PA.run(m, x0, 5 * arb.pi() / 8, sign=1, k=20, eta=0.15, K0=80)
    dy = max(float(abs(PA.mid(a - b)).mid()) for a, b in zip(y[:2 * M], ex))
    im = max(float(abs((y[i] + y[M + i]).imag).mid()) for i in range(M))
    print("dDelta %s: |y - Y*| at x0 %.3e (gain %.3e), max|Im u| %.3e, %.0f s, unconverged %s" % (d, dy, dy / float(d), im, time.time() - t, st.get("unconverged")))
    sys.stdout.flush()
