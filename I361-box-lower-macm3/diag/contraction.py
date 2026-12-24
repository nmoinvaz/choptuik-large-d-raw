#!/usr/bin/env python3
"""The contraction constant q of Lemma 1 on the disc, and whether a longer search closes: contraction.py CENTRE CUT J RDISC K..."""
import argparse, sys
from fractions import Fraction
sys.path.insert(0, "/Users/nathan/Source/choptuik-361box3/solver/inner_conv")
import nk_box_second as nk

centre, cut, J, rdisc = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), Fraction(sys.argv[4])
nk.RATIO, nk.PD = Fraction(11, 10), 9
real = nk.enclose


class Probe(Exception):
    pass


class Unused(Exception):
    pass


def enclose(N, rho, r, level, c):
    if r == 1.0: return real(N, rho, r, level, c)
    import inspect
    src = inspect.getsource(real).replace("def enclose", "def longer").replace("range(3)", "range(200)")
    ns = dict(nk.__dict__); exec(src, ns)
    up = level + 1
    y = N.get("Y", r, up); cb = N.get("c", r, up); Eb = N.get("E", r, level); Zb = N.get("Z", r, level); Pb = N.get("P", r, level)
    dc = N.get("dc", r, up); dZ = N.get("dZ", r, up); dE = N.get("dE", r, level)

    def rhs(x):
        ec = nk.math.exp(rho * (Eb + x) / 2) * (rho / 2 * cb * x + dc)
        eZ = c["beta"] * y * ec + c["gamma"] * dZ
        eP = c["eps"] * rho / 2 * eZ * (2 * Zb + eZ)
        return c["d"] * (eP + c["eps1"] * rho * (x * (Pb + eP + Eb + x) + Eb * (eP + x))) + c["kappa"] * dE

    q = (rhs(2e-8) - rhs(1e-8)) / 1e-8
    try:
        eps = ns["longer"](N, rho, r, level, c)["E"]
    except (SystemExit, OverflowError):
        eps = None
    try:
        real(N, rho, r, level, c); three = True
    except (SystemExit, OverflowError):
        three = False
    raise Probe(f"q = {q:.4f}  d = {c['d']:.3f}  three tries {'close' if three else 'fail'}  200 tries "
                f"{'give eps_E %.2e' % eps if eps is not None else 'fail'}")


nk.enclose = enclose
for k in map(int, sys.argv[5:]):
    s = nk.Interval(k, argparse.Namespace(centre=centre, cut=cut, J=J, M=51, nu1=91, L=151, Jw=160, mutate=None, rdisc=rdisc))
    nk.say = lambda *a: None
    s.defects()
    try:
        s.bounds()
    except Probe as x:
        print(f"J {J} rdisc {rdisc} e up to {float(s.b):.6f}: {x}", flush=True)
