"""Fit F(d) = (d - z) exp(a d + b) to the |det| values the plain secant logged for the phys control (launch5).
usage: python fit_pilot6_secant.py launch5_failed_pilot_D55.log   (known zero: d = -0.03 - 0.04i from the start)"""
import re
import sys

import numpy as np
from scipy.optimize import least_squares

pts = [(0j, 0.0)]
for l in open(sys.argv[1]):
    m = re.search(r"secant \d+: d ([-+0-9.e]+) ([-+0-9.e]+)i .*ln\|det/det0\| ([-+0-9.]+)", l)
    if m:
        pts.append((complex(float(m[1]), float(m[2])), float(m[3])))
d = np.array([p[0] for p in pts])
L = np.array([p[1] for p in pts])
print(len(d), "points; ln|det/det0| from", L[0], "to", L[-1])


def res(p):
    zs, a, b = p[0] + 1j * p[1], p[2] + 1j * p[3], p[4]
    return np.log(abs(d - zs)) + (a * d).real + b - L


for z0 in [(-0.03, -0.04), (-0.02, -0.02), (-0.05, -0.05), (0, 0.05)]:
    r = least_squares(res, [z0[0], z0[1], 47, 0, -np.log(abs(z0[0] + 1j * z0[1]))], xtol=1e-14, ftol=1e-14)
    print("start", z0, "-> z", np.round(r.x[:2], 4), "a", np.round(r.x[2:4], 2), "rms residual", np.linalg.norm(r.fun) / np.sqrt(len(d)))
