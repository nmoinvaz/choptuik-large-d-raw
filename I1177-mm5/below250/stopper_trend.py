#!/usr/bin/env python3
"""r = c21/c19 and the pending h23 change c23 of the below250 pilots, from each pilot's kmax_rule.txt (tools/kmax_rule.py), with
the margin of c23 to its cap and the straight line through the last two pilots, so that the stopper's approach is read from a script.

    python3 -I stopper_trend.py RAW [--selftest]

The line is a reading of two points, not a fit and not a bound; the slope between consecutive pilots is printed so a steepening shows.
--selftest plants c23 = -(4e-26 + 1e-27 (D0 - D)) on three D and requires the script's line to hit the cap at the planted D."""
import os
import re
import sys

CAP = 1e-25


def line_hit(pts):
    (d0, c0), (d1, c1) = pts[-2], pts[-1]
    slope = (c1 - c0) / (d1 - d0)
    return slope, d1 + (-CAP - c1) / slope


if "--selftest" in sys.argv:
    pts = [(D, -(4e-26 + 1e-27 * (250 - D))) for D in (240.0, 230.0, 220.0)]
    s, d = line_hit(pts)
    assert abs(s - 1e-27) < 1e-40 and abs(d - (250 - (1e-25 - 4e-26) / 1e-27)) < 1e-6, (s, d)
    bad = [(240.0, pts[0][1]), (230.0, pts[1][1]), (220.0, pts[2][1] * 1.5)]
    assert abs(line_hit(bad)[1] - d) > 1, "a perturbed point must move the hit"
    print("selftest ok")
RAW = sys.argv[1]
rows = []
for d in sorted(os.listdir(f"{RAW}/I1177-mm5/below250"), reverse=True):
    f = f"{RAW}/I1177-mm5/below250/{d}/kmax_rule.txt"
    if d.startswith("D") and os.path.exists(f):
        t = open(f).read()
        c23 = float(re.search(r"c23 ([+-][\d.e+-]+)", t).group(1))
        r = float(re.search(r"; r =? ?([\d.]+)", t).group(1))
        rows.append((float(d[1:]), r, c23))
print("| D | r = c21/c19 (bar 0.05) | c23 | cap / |c23| |")
print("|---|---|---|---|")
for D, r, c in rows:
    print(f"| {D:.4f} | {r:.5f} | {c:+.3e} | {CAP / abs(c):.2f} |")
slopes = [(rows[i][0], rows[i + 1][0], (rows[i + 1][2] - rows[i][2]) / (rows[i + 1][0] - rows[i][0])) for i in range(len(rows) - 1)]
for a, b, s in slopes:
    print(f"slope of c23 between D {a:.2f} and D {b:.2f}: {s:+.3e} per unit D")
if len(rows) >= 3:
    print(f"the last slope over the one before it: {slopes[-1][2] / slopes[-2][2]:.2f}")
s, d = line_hit([(D, c) for D, _, c in rows])
print(f"the line through the last two pilots reaches the cap {CAP:g} at D {d:.0f} (a reading of two points; the slope steepened if the ratio above exceeds 1)")
