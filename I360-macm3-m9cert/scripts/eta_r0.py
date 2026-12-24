"""eta_r0.py M zero.txt r0...: the sup|eta| a box run's start data reports (certify_M2.start_data2's e_k: c times the
smallest radius of each component's derivative balls, c = 1e-3) at start radius r0, on the certificate's ray.  e_k / c
is the floor of V0's radius at the start.  run_M's precision is raised to 384 bits.  Run from solver/proof.
The first r0 must be the certificate's (0.049): at p6, M = 9 it has to give the box runs' 2.47e-37 (--expect), else
exit 1.  --mutate=c doubles c in the formula's factor and must fail."""
import sys
import time

sys.path.insert(0, ".")
from flint import arb, ctx

import certify_M as CM
import certify_M2 as C2M
import fixed_point_M as FPM

d = list(FPM.run_M.__defaults__)
assert d[3] == 320
d[3] = 384
FPM.run_M.__defaults__ = tuple(d)

args = [a for a in sys.argv[1:] if not a.startswith("--")]
expect = float(next((a[9:] for a in sys.argv if a.startswith("--expect=")), "2.47e-37"))
M, p = int(args[0]), open(args[1]).read().strip().split(",")
ctx.prec = 320
x = [arb(v.mid()) for v in CM.exact_p(p)]
c = arb("1e-3")
first = None
for r0 in args[2:]:
    t = time.time()
    _, _, ders, _ = FPM.start_data_M(x, M, r0, CM.ARG[M], +1, "1e-3", diag=C2M.diag_for(M))
    ctx.prec = 320
    k = 2 * c if "--mutate=c" in sys.argv else c
    e = max(float((k * min(min(ders[i][q].real.rad(), ders[i][q].imag.rad()) for i in range(M + 1))).upper())
            for q in range(len(ders[0])))
    first = e if first is None else first
    print(f"r0 = {r0}: sup|eta| on the Cauchy box <= {e:.2e}, derivative floor {e / 1e-3:.2e} [{time.time() - t:.0f} s]",
          flush=True)
ok = abs(first / expect - 1) < 0.01
print(f"first r0 gives {first:.2e} against {expect:.2e}: {'PASS' if ok else 'FAIL'}")
sys.exit(0 if ok else 1)
