"""patest.py CENTRE J K:CUT...: the block columns' |I - A(t) Phi(t)| at degrees 3, 5, 7 of A's interpolant."""
import argparse, sys
from fractions import Fraction
import numpy as np
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361d200/solver/inner_conv")
import nk_box_second_wide as w
import nk_box_second as nk

centre, J, jobs = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
nk.ctx.prec = 200
nk.KDEG = 10
for job in jobs:
    k, cut = (Fraction(x) for x in job.split(":"))
    cfg = argparse.Namespace(centre=centre, cut=cut, J=J, M=51, nu1=91, L=151, Jw=160, mutate=None, rdisc="1/250", group=10)
    s = w.Wide(k, cfg)
    s.wlo = (s.cen["w"][0] - sum(abs(x) for x in s.cen["w"][1:])) / 2.0 ** nk.S
    s.nodes()
    blk = s.blk
    nus = s.nus[s.groups[0]]
    pts = np.cos(np.pi * np.arange(17) / 16)                    # ends and points between A's nodes
    sq = [blk.square(sum(s.Pk0[i] * u ** i for i in range(nk.PD + 1)), nus) for u in pts]
    for pa in (3, 5, 7):
        nk.PA = pa
        s.inverse()
        worst = 0.0; at = None
        for u, D in zip(pts, sq):
            A = sum(s.A[i] * u ** i for i in range(pa + 1))
            col = np.abs(np.eye(blk.n) - A @ D).sum(axis=0)
            if col.max() > worst: worst, at = float(col.max()), float(u)
        nk.say(f"RESULT J {J} k {k} cut {cut} h {float(s.h):.3g} e {float(s.m):.5g} PA {pa}: largest column {worst:.3e} at t = {at:.3f}")
