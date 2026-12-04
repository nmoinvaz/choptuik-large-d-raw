#!/usr/bin/env python3
"""Recompute the numbers of solver/proof/b3_ball_radii.log and b3_roottest_M3_x1.log from the stored b3_outer_*.json.
    b3_derive.py PROOF      PROOF = a checkout's solver/proof.   Prints the two logs' lines as recomputed; compare with `diff`.
Not a recorded command: the originals' command is not kept."""
import json
import os
import sys

import mpmath as mp

mp.mp.dps = 80
P = sys.argv[1]
for f in ("b3_outer_m1_lc_K120", "b3_outer_M3_K100", "b3_outer_M5_K70"):
    d = json.load(open(os.path.join(P, f + ".json")))
    best = mp.mpf(0)
    for ser in d["series"].values():
        for s in ser.values():
            re, im, r = s[-1]
            c = abs(mp.mpc(mp.mpf(re), mp.mpf(im)))
            if c:
                best = max(best, mp.mpf(r) / c)
    print(f"{f}.json max relative ball radius at the last order over all series: {float(best):.1e}")
d = json.load(open(os.path.join(P, "b3_outer_M3_K100.json")))
x1 = [k for k in d["series"] if float(k) == 1.0][0]
for n in ("B0", "D1", "D3"):
    v = []
    for k in (80, 90, 100):
        re, im, r = d["series"][x1][n][k - 1]
        v.append("%.5f" % float(abs(mp.mpc(mp.mpf(re), mp.mpf(im)) / mp.factorial(k - 1)) ** (-mp.mpf(1) / k)))
    print(f"{n} x=1 root-test |c_k/(k-1)!|^(-1/k) at k=80,90,100: {v}")
