#!/usr/bin/env python3
"""tol_test.py CENTRE.json J M: is the block inverse formed at nk_point.py's default --tol=2e-9 good when the matrices are accurate? Columns of 1 - X F' and errf, both ways."""
import json
import sys
import time
from fractions import Fraction

import numpy as np

from nk_box import ball
from nk_point import Matrices, Norms, Point, kw
from second_box_reach_361 import columns, e_of

t0 = time.time()
say = lambda *v: print(f"[{time.time() - t0:5.0f} s]", *v, flush=True)
f, J, M = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
pt = Point(ball(e_of(json.load(open(f))["D"])), Fraction(kw["rho"]), J, M, say)
full, w, Eh = pt.load(f)
pt.defect(pt.real(full), w, Eh, True, 5)
pt.st.derivative_fields()


def report(name, mt, X):
    block, beside = columns(pt, mt, X)
    wt = np.ones(len(mt.jr))
    wt[(mt.jr <= J) & (abs(mt.mr) <= M)] = (np.abs(X).sum(0) * (1 + 1e-10))[: pt.n]
    XA = max(1 / np.sqrt(1 + (mt.w0 * 0.999999) ** 2) + mt.e0, float((wt * mt.ar).max()))
    far, plain = Norms(mt, extra=True), Norms(mt)
    parts = XA * abs(far.op - plain.op), XA * plain.op * 1e-13, XA * mt.rem * plain.back
    say(f"{name}: steps {mt.m_it}, rem {mt.rem:.1e}; block {block:.4f}, next {beside:.4f}; errf parts: fields {parts[0]:.1e}, factors {parts[1]:.1e}, remainder {parts[2]:.1e}")


loose = Matrices(pt.st, J, pt.M2, pt.Lm, pt.N1, 2e-9)
Xa = pt.inverse(loose)
report("X from tol 2e-9, matrices at 2e-9", loose, Xa)
del loose
tight = Matrices(pt.st, J, pt.M2, pt.Lm, pt.N1, 1e-14)
report("X from tol 2e-9, matrices at 1e-14", tight, Xa)
report("X from tol 1e-14, matrices at 1e-14", tight, pt.inverse(tight))
