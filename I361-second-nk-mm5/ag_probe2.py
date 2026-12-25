#!/usr/bin/env python3
"""The first program's field bound AG.e and its defect at a saved centre, per (dN, dL), without the matrices (#361).

    ag_probe2.py SOLVER_DIR CENTRE dN,dL[,P] [dN,dL[,P] ...]      P: bits of the fixed-point fields (nk_fixed.P, 128)"""
import sys
import time
from fractions import Fraction

W, CENTRE, cuts = sys.argv[1], sys.argv[2], sys.argv[3:]
sys.path.insert(0, W)
for cut in cuts:
    dN, dL, *bits = cut.split(",")
    bits = int(bits[0]) if bits else 128
    sys.argv = ["nk_point.py", CENTRE, "inf", "90", "41", "--rho=1/36", "--Jc=130", "--Mc=121", f"--dN={dN}", f"--dL={dL}"]
    for name in [m for m in sys.modules if m == "nk_point"]: del sys.modules[name]
    import nk_fixed as F
    import nk_point as P
    F.P, F.ONE, F.ULP = bits, F.fmpz(1) << bits, 2.0 ** -bits
    P.ctx.prec = bits; F.TINY = P.arb(2) ** -bits
    t0 = time.time(); s = P.Point(P.arb(0), Fraction("1/36"), 90, 41, lambda *a: None); full, w, Eh = s.load(CENTRE)
    s.defect([[v.mid() for v in p] for p in s.real(full)], w.mid(), Eh, True)
    block = sum((abs(v) for v in s.inblock()), P.arb(0))
    out = (sum((abs(v) for j, p in enumerate(s.r) for i, v in enumerate(p) if j > s.Jc or abs(i - s.L) > s.Mc), P.arb(0))
           + sum((abs(v) for j, p in enumerate(s.big) for i, v in enumerate(p) if j > s.J or abs(i - s.Mc) > s.M), P.arb(0)))
    Xn = 6.20e10
    past_j = P.up(sum((abs(v) for j, p in enumerate(s.r) if j > s.Jc for v in p), P.arb(0)))
    past_m = P.up(sum((abs(v) for j, p in enumerate(s.r) if j <= s.Jc for i, v in enumerate(p) if abs(i - s.L) > s.Mc), P.arb(0)))
    print(f"  out split: j > {s.Jc} {past_j:.3e}, |mu| > {s.Mc} {past_m:.3e}, inside the box outside the block {P.up(out) - past_j - past_m:.3e}")
    R = Xn * P.up(block) + P.up(out) + s.st.AG.e * Xn
    print(f"P {bits} dN {dN} dL {dL}: N {s.N} L {s.L}  AG.e {s.st.AG.e:.3e}  c.e {s.st.c.e:.3e}  |F block| {P.up(block):.3e}  out {P.up(out):.3e}  "
          f"R <= {R:.3e} (with |X'| {Xn:.2e})  {time.time() - t0:.0f} s", flush=True)
