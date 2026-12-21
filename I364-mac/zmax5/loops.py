"""Which loops set Z_max (#364): b5_numeric.py zmax's bisection on parts of the sampled matrix L, kappa = 0.3, default
grid. Run once per M; double precision, numerical evidence. Masks keep the rows and columns named and zero the rest; the
root of each masked L is numpy's largest |eigenvalue| (a diagnostic, not zmax's bracketed root).

    cd $S && $P $OUT/loops.py 5 $OUT/loops_M5.json
    $P loops.py compare ../zmax3/loops_M3.json loops_M5.json   (the compare labels name each file's M; ../zmax3's copy says 1 and 3)
"""
import json
import os
import sys

import numpy as np

if sys.argv[1] == "compare":                             # loops.py compare loops_M1.json loops_M3.json
    a, b = (json.load(open(f)) for f in sys.argv[2:4])
    for name, z1 in a["zmax"].items():
        print(f"{name}: Z_max({a['M']}) = {z1:.6g}, Z_max({b['M']}) = {b['zmax'][name]:.6g}, factor {z1 / b['zmax'][name]:.3f}")
    sys.exit(0)
M_ARG, OUT = sys.argv[1], sys.argv[2]
sys.argv = [sys.argv[0], "zmax", f"--M={M_ARG}"]
sys.path.insert(0, os.getcwd())
import b5_numeric as BN  # noqa: E402

KAP = 0.3
COMPS = BN.COMPS
TOP = max(BN.ODD)


def mask(keep_comp, drop_ff=False, diag_only=False):
    def f(L):
        L = L.copy()
        for i, ci in enumerate(COMPS):
            for j, cj in enumerate(COMPS):
                if not (keep_comp(ci) and keep_comp(cj)):
                    L[i, j] = 0
                elif drop_ff and ci[0] == "F" and cj[0] == "F":
                    L[i, j] = 0
                elif diag_only and ci[0] == "F" and ci[1] != cj[1]:
                    L[i, j] = 0
        return L
    return f


CASES = [("full L", lambda c: True, False, False),
         ("P and Phi only (no C)", lambda c: c[0] in "PF", False, False),
         ("P and Phi, no Phi <- Phi", lambda c: c[0] in "PF", True, False),
         ("P and Phi, each harmonic alone (no coupling between harmonics)", lambda c: c[0] in "PF", False, True),
         ("P and Phi of |mu| = M only", lambda c: c[0] in "PF" and abs(c[1]) == TOP, False, False),
         ("P and Phi of |mu| = M only, no Phi <- Phi", lambda c: c[0] in "PF" and abs(c[1]) == TOP, True, False)]
w = BN.omega()
cx = dict(inner=BN.Inner(), npm=BN.NP(w), w=w, nr=6, na=9)
res = {}
for name, keep, dff, dg in CASES:
    mk = mask(keep, dff, dg)

    def rho(Z):
        gam = BN.coeff_sups(cx["inner"], cx["npm"], w, Z, KAP, 6, 9)
        return max(abs(np.linalg.eigvals(mk(BN.assemble(gam, Z, KAP)[0]))))

    lo, hi = 1e-5, 0.2                                   # geometric bisection, as b5_numeric.zcross
    z = None
    if rho(lo) < 1 < rho(hi):
        while hi / lo - 1 > 1e-5:
            mid = (lo * hi) ** 0.5
            lo, hi = (mid, hi) if rho(mid) < 1 else (lo, mid)
        z = lo
    res[name] = z
    print(f"M = {BN.M}, kappa = {KAP}: {name}: Z_max = {z:.6g}" if z else f"M = {BN.M}: {name}: no bracket")
json.dump(dict(M=BN.M, kappa=KAP, zmax=res), open(OUT, "w"), indent=1)
