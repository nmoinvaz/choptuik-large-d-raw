import sys, time, json
sys.path.insert(0, ".")
from flint import acb, arb, ctx
import certify_M as CM
import fixed_point_M as FPM
M, p = int(sys.argv[1]), open(sys.argv[2]).read().strip().split(",") if len(sys.argv) > 2 else None
N_in = int(sys.argv[3]) if len(sys.argv) > 3 else None
p = p or CM.START[M]
ctx.prec = 320
x = [arb(CM.exact_p(p)[i].mid()) for i in range(M + 1)]
path = CM.path_for(M)
c = arb("1e-3")
FPM.Maj.BOX = False
t = time.time()
centre = FPM.run_M([acb(v) for v in x], M, path[0], CM.ARG[M], None, verbose=False, kcap=40, diag=True, N_in=N_in)
FPM.report(centre)
print(f"point: {time.time() - t:.0f} s")
FPM.Maj.BOX = True
t = time.time()
outC = FPM.run_M([acb(v + arb(0, c), arb(0, c)) for v in x], M, path[0], CM.ARG[M], None, verbose=False,
                 kmins_in=centre["kmins"], N_in=centre["N"], k_in=centre["k"], diag=True)
FPM.report(outC)
print(f"Cauchy box: {time.time() - t:.0f} s")
