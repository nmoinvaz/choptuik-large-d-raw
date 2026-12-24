#!/usr/bin/env python3
"""The norms Lemma 1 takes on the disc for one interval, per radius of the disc in e.
lemma1.py CENTRE K CUT J RDISC..."""
import argparse, sys
from fractions import Fraction
sys.path.insert(0, "/Users/nathan/Source/choptuik-361box3/solver/inner_conv")
import nk_box_second as nk

centre, k, cut, J = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
s = nk.Interval(k, argparse.Namespace(centre=centre, cut=cut, J=J, M=51, nu1=91, L=151, Jw=160, mutate=None))
s.defects()
for rd in sys.argv[5:]:
    r = float(Fraction(rd) / s.h)
    print(f"rdisc {rd}: r = {r:.3f}")
    for name in ("Y", "c", "E", "Z", "P", "dc", "dZ", "dE"):
        lv = J + 2 if name in ("Y", "c", "dc", "dZ") else J + 1
        a = s.N.rows[name]
        by_degree = a[:, :lv].sum(axis=1) * r ** __import__("numpy").arange(a.shape[0])
        print(f"  {name:3s} at r {s.N.get(name, r, lv - 1):.3e}  at 1 {s.N.get(name, 1.0, lv - 1):.3e}  by degree "
              + " ".join(f"{x:.1e}" for x in by_degree))
