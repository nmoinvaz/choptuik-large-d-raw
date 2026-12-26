"""lowdiag.py CENTRE J CUT:K...: the low-power defect of Z and of Y by degree in t, and Y0's low part."""
import argparse, math, sys
from fractions import Fraction
import numpy as np
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361d200/solver/inner_conv")
import nk_box_second_wide as w
import nk_box_second as nk

centre, J, jobs = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
nk.ctx.prec = 200
nk.KDEG = 10
for job in jobs:
    cut, k = (int(x) for x in job.split(":"))
    cfg = argparse.Namespace(centre=centre, cut=cut, J=J, M=51, nu1=91, L=151, Jw=160, mutate=None, rdisc="0.003", group=10)
    s = w.Wide(k, cfg)
    s.defects()
    s.wlo = (s.cen["w"][0] - sum(abs(x) for x in s.cen["w"][1:])) / 2.0 ** nk.S
    rows = s.N.rows
    for name in ("dZ", "dE", "dc"):
        nk.say(f"  {cut}:{k} {name} powers <= {J + 1}, by t degree: " + " ".join("%.1e" % v for v in rows[name][:, :J + 2].sum(axis=1)))
    low = s.consts(None, float(nk.RHO))
    ep = nk.enclose(s.N, float(nk.RHO), 1.0, J + 1, low)
    eta = (s.N.get("c", 1.0, J + 1) + ep["c"]) * ep["Z"] + ep["c"] * s.N.get("Z", 1.0, J)
    al0 = 1 / math.hypot(1, s.wlo) + float(s.b)
    nk.say(f"  {cut}:{k} h = {float(s.h):.3g}: eps_low Z {ep['Z']:.3e}, Y0 low part at a = 2.1e7: {2.1e7 * al0 * eta:.3e}")
