#!/usr/bin/env python3
"""Compare two polished states exactly: Delta and the max |dz| of the unknowns.

    cmp_roots.py REF.npz NEW.npz [--bar=1e-24] [--mutate=shift]

Exit 1 when |Delta(NEW) - Delta(REF)| > bar. --mutate=shift adds 1e-20 to NEW's Delta first, so the check must exit 1 at the default bar.
"""
import sys
from fractions import Fraction

import numpy as np
from hpkernel.driver import load_q


def exact(z):
    return [sum(Fraction(float(p[i])) for p in z) for i in range(len(z[0]))]


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    opt = dict(x[2:].split("=") for x in sys.argv[1:] if x.startswith("--"))
    bar = float(opt.get("bar", "1e-24"))
    er, en = exact(load_q(a[0])[0]), exact(load_q(a[1])[0])
    if opt.get("mutate") == "shift":
        en[-1] += Fraction(1e-20)
    d = [x - y for x, y in zip(en, er)]
    dD = float(d[-1])
    mx = max(abs(float(x)) for x in d)
    print(f"Delta(NEW) - Delta(REF) = {dD:+.3e}  max|dz| over unknowns {mx:.3e}  bar {bar:g}  {'PASS' if abs(dD) <= bar else 'FAIL'}")
    return 0 if abs(dD) <= bar else 1


if __name__ == "__main__":
    sys.exit(main())
