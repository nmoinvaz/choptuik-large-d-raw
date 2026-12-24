#!/usr/bin/env python3
"""The zero of area 10 (located at radius 0.15, count/gap10/zero_a/e8.json) against the other runs, and its harmonics.
Radius 0.12 (zero_a12): r1 at that place, and at A + 0.002 and w + 0.001 (the tunes of locate's differences, which
stopped at max_evals); the Newton step those three give. 192 bits (zero_a/b192.json, with its Newton step) and radius 0.10
(zero_a/r10.json) if present. |F3/F1| with F1 = A and F3 = |(B3, C3)| (x2_zero_by_M.py), against x1 and x2 of hp/i1080/zeros.csv.
--mutate=shift moves the 0.12 value at the zero by its w difference: the step must then be 0.001, exit 1. Exit 0 iff the
0.12 step is under 1e-6."""
import ast
import csv
import json
import math
import os
import sys

OUT = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
Z = OUT + "/count/gap10"
ZEROS = "C:/Users/nathan/Source/choptuik-1326hw/hp/i1080/zeros.csv"
mut = "--mutate=shift" in sys.argv


def rec(f):
    with open(f"{Z}/{f}") as fh:
        return json.load(fh)


def r1(d):
    return complex(*map(float, d["r1"]))


e8 = rec("zero_a/e8.json")
A, w, B3, C3 = (float(x) for x in e8["p_tuned"])
print(f"radius 0.15: A {e8['p_tuned'][0][:14]}, w/w_inf {e8['p_tuned'][1][:14]}, |r1| {abs(r1(e8)):.2e}, {e8['status']}")
e1, e2, e3 = (rec(f"zero_a12/e{i}.json") for i in (1, 2, 3))
z0, zA, zw = r1(e1), r1(e2), r1(e3)
if mut:
    z0 = zw
a, b = (zA - r1(e1)) / 0.002, (zw - r1(e1)) / 0.001
det = a.real * b.imag - b.real * a.imag
dA = -(z0.real * b.imag - b.real * z0.imag) / det
dw = -(a.real * z0.imag - z0.real * a.imag) / det
print(f"radius 0.12: |r1| at the 0.15 zero {abs(z0):.2e} ({e1['status']}), at A + 0.002 {abs(zA):.2e} "
      f"({e2['status']}), at w + 0.001 {abs(zw):.2e} ({e3['status']}); Newton step dA {dA:+.1e}, dw {dw:+.1e}")
step = math.hypot(dA, dw)
for name, f in (("192 bits, order 30, tolerance 1e-30, radius 0.15", "zero_a/b192.json"),
                ("radius 0.10", "zero_a/r10.json")):
    if os.path.exists(f"{Z}/{f}"):
        d = rec(f)
        print(f"{name}: {d['status']}, |r1| {abs(r1(d)):.2e}" if d.get("r1") else f"{name}: {d['status']}, no r1")
        if f.endswith("b192.json") and d["status"] == "converged":
            with open(f"{OUT}/logs/locate10.log") as fh:      # the Jacobian locate printed at radius 0.15
                (p0, q0), (p1, q1) = ast.literal_eval(next(x for x in fh if x.startswith("LOCATED")).split("Jacobian ")[1])
            z, det2 = r1(d), p0 * q1 - q0 * p1
            print(f"   with the radius-0.15 Jacobian its Newton step is dA {-(z.real * q1 - q0 * z.imag) / det2:+.1e}, "
                  f"dw {-(p0 * z.imag - z.real * p1) / det2:+.1e}")
    else:
        print(f"{name}: no record")
print(f"new zero: F1 {A:.6f}, F3 {math.hypot(B3, C3):.6f}, |F3/F1| {math.hypot(B3, C3) / A:.4f}")
with open(ZEROS) as fh:
    for r in csv.DictReader(fh):
        if r["zero"] in ("x1", "x2") and r["M"] == "3":
            F1, F3 = float(r["A"]), math.hypot(float(r["B3"]), float(r["C3"]))
            print(f"{r['zero']} (A {F1:.6f}, w/w_inf {float(r['wf']):.6f}): |F3/F1| {F3 / F1:.4f}")
good = step < 1e-6
print(f"ZERO {'PASS' if good else 'FAIL'}: 0.12 step {step:.1e}" + (" [mutated: shift]" if mut else ""))
sys.exit(0 if good else 1)
