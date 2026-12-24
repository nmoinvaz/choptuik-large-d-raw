#!/usr/bin/env python3
"""Which side of the edge A = 7.0125 the zero of area 10 falls on: edge10.py [--mutate=coarse]. The winding of the two
level-4 boxes beside the edge and of the 0.025 box around the zero, from the counted grid plus the points of edge.jsonl
on that edge. --mutate=coarse leaves edge.jsonl out, and the check then fails."""
import cmath
import math
import os
import sys

OUT = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-1326hw/solver/inner_stokes")
import gap_count as G  # noqa: E402

ZERO = (7.012253155, 0.502467316)
_, val, _ = G.read(f"{OUT}/count/gap10/g_grid.jsonl")
coarse = "--mutate=coarse" in sys.argv[1:]
if not coarse:
    val.update(G.read(f"{OUT}/count/gap10/edge.jsonl")[1])
ix = G.index(val)
got = {}
for box in ((7.00625, 7.0125, 0.5, 0.50625), (7.0125, 7.01875, 0.5, 0.50625), (7.0, 7.025, 0.5, 0.525)):
    pts = G.boundary(ix, *box)
    wd, big = G.winding(val, pts)
    got[box] = wd, G.holds(box, ZERO)
    print(f"A {box[0]:g}-{box[1]:g}, w {box[2]:g}-{box[3]:g}: {len(pts)} points, winding {wd:+d}, largest step "
          f"{big:.1f} deg, holds the located zero: {got[box][1]}")
edge = sorted(k for k in val if k[0] == 7.0125 and 0.5 <= k[1] <= 0.50625)
for p, q in zip(edge, edge[1:]):
    print(f"   edge step w {p[1]:.9g} -> {q[1]:.9g}: {math.degrees(cmath.phase(val[q] / val[p])):+.1f} deg")
ok = all(abs(wd) == int(inside) for wd, inside in got.values())
print(f"EDGE {'PASS' if ok else 'FAIL'}: every box winds once if it holds the located zero, else not"
      + (" [mutated: coarse]" if coarse else ""))
sys.exit(0 if ok else 1)
