"""H0 at the second M = 5 zero: step (i)'s start data over p^ +- hb at r0 0.0622 (ray 5pi/16), as the certificate's box runs call it.
usage: h0M5.py HB [--mutate=widen|shift]   widen: the real box is 0.5 wide (the fixed point must NOT verify, exit 1); shift: p^ moved by 0.5 in A (still verifies: not a control)
"""
import sys, json
sys.path.insert(0, '/home/nathan/Source/choptuik-360s5/solver/proof')
import certify_M as C
from flint import arb, ctx
FPM = C.fpm_module()
hb = sys.argv[1]
mut = next((a.split("=")[1] for a in sys.argv[2:] if a.startswith("--mutate=")), None)
p = json.load(open('/home/nathan/Source/choptuik-360s5/solver/proof/data/A_M_refine_M5_s2b.json'))['p_out']
ctx.prec = 320
if mut == "shift":
    p = [str(arb(p[0]) + arb("0.5"))] + list(p[1:])
if mut == "widen":
    hb = "0.5"
out = FPM.start_data_M([arb(v, hb) for v in p], 5, "0.0622", C.ARG[5], +1, "1e-3", diag=True, verbose=True)
print("H0 OK: start data verified over p^ +- " + hb + (f" (mutation {mut}: NOT expected)" if mut else ""))
