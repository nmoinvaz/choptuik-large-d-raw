#!/usr/bin/env python3
"""Does area 10's sheet residual depend on the radius above A = 6? Rows w = 1.0 and 1.1, radius 0.12 (count/radius12),
0.15 (count/radius15) and 0.10 (count/radius10). For each radius: the sheet residual (gap_count.edge_resid) on the
steps between neighbors, and against 0.12 at the same point the tuned (B3, C3) and r1. --mutate=shift adds 0.068 to B3
of one point at each radius: must exit 1. A radius with no valued point is reported and not tested.
Exit 0 iff 0.12 has points and every residual is within gap_count.SHEET."""
import cmath
import json
import math
import os
import sys

OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-1326hw/solver/inner_stokes")
import gap_count as G  # noqa: E402

mut = "--mutate=shift" in sys.argv


def load(d):
    recs = {}
    with open(os.path.join(OUT, "count", d, "g_grid.jsonl")) as fh:
        for line in fh:
            r = json.loads(line)
            k = (round(float(r["A"]), 9), round(float(r["w"]), 9))
            if r["status"] == "converged" and k[0] > 6 and k[1] in (1.0, 1.1):
                recs[k] = r
    out = {}
    for k, r in recs.items():
        with open(r["file"]) as fh:
            d = json.load(fh)
        out[k] = ([float(x) for x in d["p_tuned"][2:]], [[float(x) for x in row] for row in d["C"]],
                  complex(float(d["r1"][0]), float(d["r1"][1])))
    if mut and out:
        k = sorted(out)[len(out) // 2]
        out[k] = ([out[k][0][0] + 0.068] + out[k][0][1:], out[k][1], out[k][2])
    return out


base = load("radius12")
ok = True
for name, d in (("0.12", "radius12"), ("0.15", "radius15"), ("0.10", "radius10")):
    pts = base if d == "radius12" else load(d)
    with open(os.path.join(OUT, "count", d, "g_grid.jsonl")) as fh:
        dead = sum(r["status"] == "no value" and float(r["A"]) > 6 for r in map(json.loads, fh))
    if not pts:
        ok &= d != "radius12"
        print(f"radius {name}: no point above A 6 valued, {dead} with no value at the time limit")
        continue
    res = []
    for k in pts:
        for q in ((round(k[0] + 0.1, 9), k[1]), (k[0], round(k[1] + 0.1, 9))):
            if q in pts:
                res.append(G.edge_resid(pts[k][:2], pts[q][:2], k, q))
    good = bool(res) and max(res) <= G.SHEET
    ok &= good
    line = (f"radius {name}: {len(pts)} points above A 6, {len(res)} steps, sheet residual max {max(res):.2e}, median "
            f"{sorted(res)[len(res) // 2]:.2e} (bar {G.SHEET:g}): {'PASS' if good else 'FAIL'}")
    both = [k for k in pts if k in base]
    if d != "radius12" and both:
        dp = max(max(abs(a - b) for a, b in zip(pts[k][0], base[k][0])) for k in both)
        ph = max(abs(math.degrees(cmath.phase(pts[k][2] / base[k][2]))) for k in both)
        mag = max(abs(abs(pts[k][2]) / abs(base[k][2]) - 1) for k in both)
        line += (f"; against 0.12 at {len(both)} points: |B3, C3| differ by at most {dp:.2e}, arg r1 by {ph:.2e} deg, "
                 f"|r1| by {mag:.2e} of itself")
    print(line)
print(f"RADIUS {'PASS' if ok else 'FAIL'}" + (" [mutated: shift]" if mut else ""))
sys.exit(0 if ok else 1)
