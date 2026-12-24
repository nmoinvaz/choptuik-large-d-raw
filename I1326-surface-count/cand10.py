#!/usr/bin/env python3
"""The second leaf of area 10 that winds with no step above the bisection's bar: cand10.py. Its boundary and the leaf's
quarters with the five points added, and r1 there across and along the direction of r1 at its first corner."""
import cmath
import math
import os
import sys

OUT = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-1326hw/solver/inner_stokes")
import gap_count as G  # noqa: E402

_, val, _ = G.read(f"{OUT}/count/gap10/g_grid.jsonl")
val.update(G.read(f"{OUT}/count/gap10/edge.jsonl")[1])
ix = G.index(val)
for box in ((6.275, 6.3, 0.45, 0.475), (6.275, 6.2875, 0.45, 0.4625), (6.2875, 6.3, 0.45, 0.4625),
            (6.275, 6.2875, 0.4625, 0.475), (6.2875, 6.3, 0.4625, 0.475)):
    pts = G.boundary(ix, *box)
    if all(k in val for k in ((box[0], box[2]), (box[1], box[2]), (box[1], box[3]), (box[0], box[3]))):
        wd, big = G.winding(val, pts)
        print(f"A {box[0]:g}-{box[1]:g}, w {box[2]:g}-{box[3]:g}: {len(pts)} points, winding {wd:+d}, largest step "
              f"{big:.1f} deg")
    else:
        print(f"A {box[0]:g}-{box[1]:g}, w {box[2]:g}-{box[3]:g}: a corner not tuned")
for k in sorted(k for k in val if 6.275 <= k[0] <= 6.3 and 0.45 <= k[1] <= 0.475):
    print(f"   ({k[0]:.9g}, {k[1]:.9g}) |r1| {abs(val[k]):.3e} arg {math.degrees(cmath.phase(val[k])):8.2f}")
