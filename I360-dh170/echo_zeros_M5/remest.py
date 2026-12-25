"""remest.py CKPT LEGINDEX T0 H [H...]: size of the first Taylor remainder of the second variation H at a stored C2 state.
The centre state c and the first-variation columns cV of CKPT's sets, the leg's series at T0; Psi_l with Psi_0 = 0.
Per pair (j, k) of the six directions: max over rows of |h^l Psi_l| for l = 16 (last included) and l = 17 (first
remainder), against the sum over l <= 16, grouped by max(j, k) (0..3 against 4, 5). No integration: one series."""
import json, sys
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/proof")
import numpy as np
from flint import acb, arb, acb_mat, ctx
import certify_M_sys as CS, certify_M_lohner as CL, certify_M as CM
import certify_M2_lohner as C2

ck, kleg, t0 = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
hs = [float(x) for x in sys.argv[4:]]
ctx.prec = 256
d = json.load(open(ck))
c, Q, q, var, w2, pdx = C2.load2(d["sets"])
print(f"{ck}: leg {d['leg']} t {float.fromhex(d['t']):.6f} h {float.fromhex(d['h']):.3e} total_steps {d['total_steps']}")
s = CS.SysM(5)
leg = CS.legs_for(CM.path_for(5))[kleg]
m = 6
pairs = C2.pair_list(m)
cV = var[0]
NJ = 28
_, cx = CL.taylor_Y(s, leg, acb(t0), c, NJ)
Vk, Ak = C2.taylor_VA(s, cx, NJ)
beta = C2.pair_sources(s, cx, Vk, cV, pairs, NJ - 1)
Psi = C2.psi_coeffs(Ak, beta, acb_mat(s.n, len(pairs)), NJ)
def mag(l, p):
    return max(float(abs(Psi[l][i, p]).upper()) for i in range(s.n))
for h in hs:
    print(f"h = {h:g}   leg {leg.kind}, t0 {t0}")
    print("  group  rel rem l=17 (|h^17 Psi_17| / sum_{l<=16} |h^l Psi_l|, max over pairs)   rel l=16 term   rel l=23   max coefficient ratio |h Psi_{l+1}/Psi_l|, l=14..16")
    for name, sel in (("max(j,k)<=3", lambda j, k: max(j, k) <= 3), ("max(j,k)>=4", lambda j, k: max(j, k) >= 4)):
        r17, r16, r23, rho = 0.0, 0.0, 0.0, 0.0
        for p, (j, k) in enumerate(pairs):
            if not sel(j, k): continue
            S = sum(h ** l * mag(l, p) for l in range(0, 17)) + 1e-300
            r17 = max(r17, h ** 17 * mag(17, p) / S)
            r16 = max(r16, h ** 16 * mag(16, p) / S)
            r23 = max(r23, h ** 23 * mag(23, p) / S)
            for l in (14, 15, 16):
                if mag(l, p) > 0: rho = max(rho, h * mag(l + 1, p) / mag(l, p))
        print(f"  {name:12s} {r17:.3e}   {r16:.3e}   {r23:.3e}   {rho:.3f}")
