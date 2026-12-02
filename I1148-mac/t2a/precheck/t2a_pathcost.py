"""Where B2's form-S path spends its time, per step, at the planted root of T2 (#1148, amendment (a)'s pre-check).

Wraps path.ho_step to print, for each step, x_b, the step's wall and CPU seconds, and its Taylor series, Newton
iterations and halvings (the differences of path.run's counters).

    python3 t2a_pathcost.py D1,D2 [k] [eta] [rc, z of leg 2's start, default 0.7] [bits, default 282]
"""
import sys
import time

sys.path.insert(0, "/Users/nathan/Source/choptuik-1148/hp/trackb2")
from flint import acb, arb, ctx

import path as PA
import t2_source as T

ctx.prec = int(sys.argv[5]) if len(sys.argv) > 5 else 282
M = 8
k = int(sys.argv[2]) if len(sys.argv) > 2 else 20
eta = float(sys.argv[3]) if len(sys.argv) > 3 else 0.15
rc = float(sys.argv[4]) if len(sys.argv) > 4 else 0.7
S = T.make_source(arb)
orig = PA.ho_step


def wrapped(model, xa, ya, xb, kk, tol, stats, ypred=None, Ta=None):
    s0 = dict(stats)
    t, c = time.time(), time.process_time()
    out = orig(model, xa, ya, xb, kk, tol, stats, ypred=ypred, Ta=Ta)
    print("  step to x %s: %.1f s, cpu %.1f s, series %d, newton %d, halvings %d" % (
        PA.mid(xb).str(4), time.time() - t, time.process_time() - c, stats["series"] - s0["series"],
        stats["newton"] - s0["newton"], stats.get("halvings", 0) - s0.get("halvings", 0)))
    sys.stdout.flush()
    return out


PA.ho_step = wrapped
for D in [int(v) for v in sys.argv[1].split(",")]:
    n = arb(D - 2)
    th = [arb.pi() * i / M for i in range(M)]
    Pst = [S["P"](arb(0), t_, n) for t_ in th]
    c0st = [S["c0"](arb(0), t_, n) for t_ in th]
    x0 = arb("0.2") * n.sqrt()
    ex = [S["p"](acb(x0), th[i], n) for i in range(M)] + [S["m"](acb(x0), th[i], n) for i in range(M)]
    print("D %d, k %d, eta %s, rc %s, bits %d, x0 %s" % (D, k, eta, rc, ctx.prec, x0.str(5)))
    sys.stdout.flush()
    t, c = time.time(), time.process_time()
    y, st, _ = PA.run(PA.FormS(n, arb(T.CONSTS["Delta"]), M, Pst, c0st, src=S), x0, 5 * arb.pi() / 8, sign=1, k=k,
                      eta=eta, K0=80, rc=rc)
    dy = max(float(abs(PA.mid(a - b)).mid()) for a, b in zip(y[:2 * M], ex))
    print("D %d total: max|y - Y*| at x0 %.3e, %.0f s, cpu %.0f s, steps %d, series %d, newton %d, halvings %d" % (
        D, dy, time.time() - t, time.process_time() - c, st["steps"], st["series"], st["newton"],
        st.get("halvings", 0)))
    sys.stdout.flush()
