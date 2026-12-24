#!/usr/bin/env python3
"""diagnk.py START J M RHO [DAMP]: one step of nk_point.py's center iteration, and where the residual sits before and after it
(block: j <= J and |mu| <= M; powers: j > J; harmonics: |mu| > M), by sum of moduli. A scratch diagnostic."""
import sys
from fractions import Fraction

args = sys.argv[1:]
start, J, M, rho = args[0], int(args[1]), int(args[2]), args[3]
sys.argv = ["nk_point.py", start, "inf", str(J), str(M), "--Jc=130", "--Mc=121", f"--rho={rho}"]
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361ms345/solver/inner_conv")
import nk_point as nk
from flint import arb

s = nk.Point(arb(0), Fraction(rho), J, M, lambda *v: print(*v, flush=True))


def regions(tag):
    Mc = s.Mc; t = dict(block=0.0, powers=0.0, harmonics=0.0)
    for j in range(s.Jc + 1):
        for i, v in enumerate(s.big[j]):
            a = float(abs(v).mid()); mu = abs(i - Mc)
            t["harmonics" if mu > M else "powers" if j > J else "block"] += a
    print(tag, " ".join(f"{k} {v:.2e}" for k, v in t.items()), flush=True)


full, w, Eh = s.load(start)
s.defect([[v.mid() for v in p] for p in s.real(full)], arb(w).mid(), Eh); regions("start:")
w0 = s.w
s.newton(full, w, Eh, 0.0, 1); regions("after one step:"); print("Delta", float(2 * arb.pi() / w0), "->", float(2 * arb.pi() / s.w))
