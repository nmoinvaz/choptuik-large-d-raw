#!/usr/bin/env python3
"""The second zero of area 10 (located at radius 0.15, count/gap10/zero_b) against the other runs, and its |F3/F1| with
F1 = A and F3 = |(B3, C3)|: zero2.py [--mutate=shift]. Radius 0.12 (zero_b12): where locate ends. 192 bits (b192.json,
with its Newton step on the radius-0.15 Jacobian) and radius 0.10 (r10.json). --mutate=shift moves the 0.12 place by
1e-3 in w: exit 1. Exit 0 iff the 0.12 place is within 1e-6 of the 0.15 one."""
import ast
import json
import math
import os
import sys

OUT = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
Z = OUT + "/count/gap10"
mut = "--mutate=shift" in sys.argv


def load(f):
    with open(f"{Z}/{f}") as fh:
        return json.load(fh)


def r1(d):
    return complex(*map(float, d["r1"]))


def located(d):
    with open(f"{Z}/{d}/locate.jsonl") as fh:
        return [json.loads(line) for line in fh][-1]


z = located("zero_b")
rec = load("zero_b/" + os.path.basename(z["file"].replace("\\", "/")))
B3, C3 = (float(x) for x in rec["p_tuned"][2:])
print(f"radius 0.15: A {z['A']:.9f}, w/w_inf {z['w']:.9f}, |r1| {abs(r1(z)):.2e}, {z['status']}")
good = False
if os.path.exists(f"{Z}/zero_b12/locate.jsonl"):
    y = located("zero_b12")
    wy = y["w"] + (1e-3 if mut else 0)
    d = math.hypot(y["A"] - z["A"], wy - z["w"])
    good = d < 1e-6 and y["status"] == "converged"
    print(f"radius 0.12: A {y['A']:.9f}, w/w_inf {wy:.9f}, |r1| {abs(r1(y)):.2e}, {y['status']}; {d:.1e} from the 0.15 "
          "place")
else:
    print("radius 0.12: no record")
for name, f in (("192 bits, order 30, tolerance 1e-30, radius 0.15", "zero_b/b192.json"),
                ("radius 0.10", "zero_b/r10.json")):
    if not os.path.exists(f"{Z}/{f}"):
        print(f"{name}: no record")
        continue
    d = load(f)
    print(f"{name}: {d['status']}, |r1| {abs(r1(d)):.2e}" if d.get("r1") else f"{name}: {d['status']}, no r1")
    if f.endswith("b192.json") and d["status"] == "converged":
        with open(f"{OUT}/logs/locate_b.log") as fh:      # the Jacobian locate printed at radius 0.15
            (p0, q0), (p1, q1) = ast.literal_eval(next(x for x in fh if x.startswith("LOCATED")).split("Jacobian ")[1])
        v, det = r1(d), p0 * q1 - q0 * p1
        print(f"   with the radius-0.15 Jacobian its Newton step is dA {-(v.real * q1 - q0 * v.imag) / det:+.1e}, "
              f"dw {-(p0 * v.imag - v.real * p1) / det:+.1e}")
print(f"second zero: F1 {z['A']:.6f}, F3 {math.hypot(B3, C3):.6f}, |F3/F1| {math.hypot(B3, C3) / z['A']:.4f}")
print(f"ZERO2 {'PASS' if good else 'FAIL'}" + (" [mutated: shift]" if mut else ""))
sys.exit(0 if good else 1)
