"""Pre-check of amendment (a)'s start (#1148): the path at T2's start with s = 1e-17, without tangents.

Builds the start exactly as t2_mms.py does (seed 1148: P noise, then c0 noise, then Delta* + s), and runs the path with
the offsets of each mode: all (P, c0 and Delta together, the start itself), or one alone. Prints max|y - Y*| at x0 over
the p and m lanes and max|Im u|; the start is inside the linear range when these are small (the pilot's gain: linear to
at least 3.4e-4 at x0).

    python3 t2a_precheck.py D1,D2 [s] [modes: all,c0,P,Delta,none; default all]
"""
import random
import sys
import time

sys.path.insert(0, "/Users/nathan/Source/choptuik-1148/hp/trackb2")
from flint import acb, arb, ctx

import path as PA
import t2_source as T

ctx.prec = 282
s_txt = sys.argv[2] if len(sys.argv) > 2 else "1e-17"
s0 = arb(s_txt)
modes = (sys.argv[3] if len(sys.argv) > 3 else "all").split(",")
M = 8
t_s = time.time()
S = T.make_source(arb)
print("make_source %.0f s" % (time.time() - t_s))
sys.stdout.flush()
for D in [int(v) for v in sys.argv[1].split(",")]:
    n = arb(D - 2)
    th = [arb.pi() * i / M for i in range(M)]
    Pst = [S["P"](arb(0), t, n) for t in th]
    c0st = [S["c0"](arb(0), t, n) for t in th]
    Dst = arb(T.CONSTS["Delta"])
    x0 = arb("0.2") * n.sqrt()
    ex = [S["p"](acb(x0), th[i], n) for i in range(M)] + [S["m"](acb(x0), th[i], n) for i in range(M)]
    rnd = random.Random(1148)
    uP = [rnd.uniform(-1, 1) for _ in range(M)]
    uc = [rnd.uniform(-1, 1) for _ in range(M)]
    for mode in modes:
        P = [p * (1 + arb(u) * s0) if mode in ("all", "P") else p for p, u in zip(Pst, uP)]
        c0 = [c * (1 + arb(u) * s0) if mode in ("all", "c0") else c for c, u in zip(c0st, uc)]
        Dl = Dst + s0 if mode in ("all", "Delta") else Dst
        t, c = time.time(), time.process_time()
        try:
            y, st, _ = PA.run(PA.FormS(n, Dl, M, P, c0, src=S), x0, 5 * arb.pi() / 8, sign=1, k=20, eta=0.15, K0=80)
        except ZeroDivisionError as e:
            print("D %d s %s %s: path breaks (%s), %.0f s" % (D, s_txt, mode, e, time.time() - t))
            continue
        dy = max(float(abs(PA.mid(a - b)).mid()) for a, b in zip(y[:2 * M], ex))
        im = max(float(abs((y[i] + y[M + i]).imag).mid()) for i in range(M))
        print("D %d s %s %s: max|y - Y*| at x0 %.3e, max|Im u| %.3e, unconverged %s, %.0f s, cpu %.0f s, steps %d, "
              "series %d, newton %d, halvings %d" % (D, s_txt, mode, dy, im, st.get("unconverged"), time.time() - t,
                                                     time.process_time() - c, st["steps"], st["series"], st["newton"],
                                                     st.get("halvings", 0)))
        sys.stdout.flush()
