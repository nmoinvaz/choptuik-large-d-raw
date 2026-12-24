import sys, time
sys.path.insert(0, ".")
from flint import acb, arb, ctx
import certify_M as CM
import fixed_point_M as FPM
M = 9
ctx.prec = 320
path = CM.path_for(M)
for name, ps in (("START", CM.START[9]), ("p6", open(sys.argv[1]).read().strip().split(","))):
    x = [arb(CM.exact_p(ps)[i].mid()) for i in range(M + 1)]
    for prec in (320, 384, 448):
        FPM.Maj.BOX = False
        t = time.time()
        o = FPM.run_M([acb(v) for v in x], M, path[0], CM.ARG[M], None, prec=prec, verbose=False, kcap=40, diag=True)
        N, kin = o["N"], o["kmins"]
        exp = [N, N] * len(o["sa"].odd) + [N - 1] * len(o["sa"].even)
        print(f"{name} prec {prec}: N {N}, ok {o['ok']}, struct_ok {o['struct_ok']}, low_ok {o['low_ok']}, orders minus "
              f"structural {sorted(set(a - b for a, b in zip(kin, exp)))}, {time.time() - t:.0f} s", flush=True)
