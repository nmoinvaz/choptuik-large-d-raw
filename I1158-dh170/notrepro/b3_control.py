#!/usr/bin/env python3
"""Control for b3_derive.py: three mutated copies of the stored JSONs; each must change the derived output.
    b3_control.py PROOF SCRATCHDIR      (the first version of this control mutated the 10th digit of one coefficient, which the
                                         5-digit root test cannot show; it did not fire: b3/control_first_version_did_not_fire.txt)"""
import json
import os
import subprocess
import sys

P, S = os.path.expanduser(sys.argv[1]), sys.argv[2]
os.makedirs(S, exist_ok=True)
stored = subprocess.run([sys.executable, "b3_derive.py", P], capture_output=True, text=True).stdout
names = ("b3_outer_m1_lc_K120", "b3_outer_M3_K100", "b3_outer_M5_K70")


def derive_with(mutate):
    for f in names:
        d = json.load(open(f"{P}/{f}.json"))
        mutate(f, d)
        json.dump(d, open(f"{S}/{f}.json", "w"))
    return subprocess.run([sys.executable, "b3_derive.py", S], capture_output=True, text=True).stdout


def x1(d):
    return [k for k in d["series"] if float(k) == 1.0][0]


def coeff_x1p5(f, d):                      # B0's order-80 coefficient at x = 1 (real part) times 1.5: shows in the root test
    if f == "b3_outer_M3_K100":
        e = d["series"][x1(d)]["B0"][79]
        e[0] = repr(float(e[0]) * 1.5) if abs(float(e[0])) < 1e300 else e[0]


def radius_x10(f, d):                      # the last-order radius of one entry of the M = 5 file times 10: shows in the ball radii
    if f == "b3_outer_M5_K70":
        for ser in d["series"].values():
            for s in ser.values():
                s[-1][2] *= 10


def order_off_by_one(f, d):                # the root test reading c_{k+1} for c_k: shows in all three values
    if f == "b3_outer_M3_K100":
        for ser in d["series"].values():
            for n, s in ser.items():
                s.insert(0, s[0])


for name, fn in (("B0 order-80 coefficient x 1.5", coeff_x1p5), ("M = 5 last-order radii x 10", radius_x10), ("M = 3 series shifted by one order", order_off_by_one)):
    out = derive_with(fn)
    print(f"{name:40s} derived output equals the stored one: {out == stored} (must be False)")
