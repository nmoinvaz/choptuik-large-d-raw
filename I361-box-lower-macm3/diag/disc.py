#!/usr/bin/env python3
"""Do Lemmas 1 and 3 close on the disc, and what is M there: disc.py CENTRE CUT J RDISC K..."""
import argparse, sys
from fractions import Fraction
sys.path.insert(0, "/Users/nathan/Source/choptuik-361box3/solver/inner_conv")
import nk_box_second as nk

centre, cut, J, rdisc = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), Fraction(sys.argv[4])
nk.RATIO, nk.PD = Fraction(11, 10), 9
for k in map(int, sys.argv[5:]):
    s = nk.Interval(k, argparse.Namespace(centre=centre, cut=cut, J=J, M=51, nu1=91, L=151, Jw=160, mutate=None, rdisc=rdisc))
    nk.say = lambda *a: None
    s.defects()
    try:
        s.bounds()
        d = s.disc
        print(f"J {J} rdisc {rdisc} e up to {float(s.b):.6f}: r {d['r']:.1f} d {d['d']:.2f} M {d['Mh']:.3g} Mw {d['Mw']:.3g} "
              f"tau at PD 9 {d['tau']:.2e}", flush=True)
    except SystemExit as x:
        print(f"J {J} rdisc {rdisc} e up to {float(s.b):.6f}: {x}", flush=True)
