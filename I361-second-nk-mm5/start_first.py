#!/usr/bin/env python3
"""start_first.py STATE.npz OUT.csv: a state of conv.py at D = inf as the start file of `nk_second.py centre`
(columns j, mu, re, im, unscaled; omega in the row j = -1).  STATE is made by
  python3 conv.py zero first 60 0.04 3,9,15,21,27,33,41 --out=STATE.npz"""
import sys
import numpy as np
import conv

s, x = conv.load(sys.argv[1]); D, w = s.unpack(x)
assert s.e == 0
with open(sys.argv[2], "w") as f:
    f.write("j,mu,re,im\n-1,0,%.17g,0\n" % w)
    for j in range(s.J + 1):
        for k, mu in zip(s.o, s.mu[s.o]):
            v = D[j, k] / s.rho ** j
            f.write("%d,%d,%.17g,%.17g\n" % (j, mu, v.real, v.imag))
print("omega %.16f, Delta %.14f" % (w, 2 * np.pi / w))
