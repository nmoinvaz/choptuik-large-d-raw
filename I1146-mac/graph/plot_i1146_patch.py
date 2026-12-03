#!/usr/bin/env python3
"""i1146_patch_vs_shift.svg: is a far point's Delta shift the patch's error being removed? (#1146, patch_vs_shift.py).

Top panel: |s_k| of the M 48 releases h13 to h19 against D, with the dashed line a shift that is the patch's error with a gain
independent of D would follow (R = 1: |s_k(50000)| p_k(D) / p_k(50000), through D 50000's measured shift). Triangles mark a shift
at its D's floor (an upper bound only).
Bottom panel: R_k(D) = [|s_k(D)| / |s_k(50000)|] / [p_k(D) / p_k(50000)] at D 10000 and 20000. Shaded: the OK band [1/3, 3];
dashed: the BAD limits 1/10 and 10 written in patch_vs_shift.py.
Standard library only; the primitives are data_graphs.py, vendored in choptuik-large-d hp/ (pass that directory).

    python3 plot_i1146_patch.py patch_vs_shift.csv <path to choptuik-large-d/hp> out.svg <raw commit>
"""
import csv
import math
import sys

CSV, HP, OUT, RAW_REV = sys.argv[1:5]
sys.path.insert(0, HP)
from data_graphs import (GRID, INK, SERIES, SURFACE, Svg, axes, better_hint, callout, caption, footnote,  # noqa: E402
                         legend, marker)

REPO = "https://github.com/nmoinvaz/choptuik-large-d"
WIDTH, X, W = 900, 96, 690
HA, HB = 300, 250
FAR = (10000, 20000, 50000)
KS = (15, 17, 19, 13)  # h13 last: neutral slot, the harmonic whose shift is not at issue
COLOR = {15: SERIES[0], 17: SERIES[1], 19: SERIES[2], 13: SERIES[9]}
SHAPE = {15: "circle", 17: "square", 19: "diamond", 13: "cross"}

cells = {}
for r in csv.DictReader(open(CSV)):
    cells[(int(r["D"]), int(r["k"]))] = (float(r["abs_shift"]), float(r["p_cubic_vs_Q4"]), int(r["at_floor"]))
s = lambda D, k: cells[(D, k)][0]
p = lambda D, k: cells[(D, k)][1]
pred = lambda D, k: s(50000, k) * p(D, k) / p(50000, k)
R = lambda D, k: (s(D, k) / s(50000, k)) / (p(D, k) / p(50000, k))
lg = lambda v: math.log10(v)

svg = Svg(WIDTH)
dec = sorted(-lg(R(D, 19)) for D in (10000, 20000))
svg.text(16, 28, f"h15's and h17's shifts fall with D as the patch's error does; h19's falls at least {dec[0]:.1f} to {dec[1]:.1f} decades faster",
         size=15, fill=INK, weight="bold")

# panel A
y = caption(svg, X, 58, "|Delta shift| of the M 48 release against D",
            "solid: measured. dashed with rings: a shift that is the patch's error with a gain independent of D (R = 1), through D 50000.")
xa, ya = axes(svg, X, y, W, HA, (7000, 70000, "log"), (1e-33, 1e-15, "log"), "far point D", "|Delta shift| (log10 scale)",
              xfmt=lambda v: f"{v:g}",
              yfmt=lambda v: f"1e{int(round(lg(v)))}" if abs(lg(v) - round(lg(v))) < 1e-9 and round(lg(v)) % 3 == 0 else "")
better_hint(svg, X, y, W, HA, "right", label="smaller", reverse=True)
print(f"{'k':>3} {'D':>6} {'|s_k|':>11} {'R=1 value':>11} {'p_k':>11} {'floor':>5}")
for k in KS:
    c = COLOR[k]
    svg.add(f'<polyline points="{" ".join(f"{xa(D):.1f},{ya(s(D, k)):.1f}" for D in FAR)}" fill="none" stroke="{c}" stroke-width="2"/>')
    svg.add(f'<polyline points="{" ".join(f"{xa(D):.1f},{ya(pred(D, k)):.1f}" for D in FAR)}" fill="none" stroke="{c}" '
            f'stroke-width="1.5" stroke-dasharray="5 4"/>')
    for D in FAR:
        fl = cells[(D, k)][2]
        marker(svg, "triangle-down" if fl else SHAPE[k], xa(D), ya(s(D, k)), c,
               f"h{k}, D {D}: |s| {s(D, k):.4e}" + (" (at its D's floor: upper bound)" if fl else ""))
        if D != 50000:
            svg.add(f'<circle cx="{xa(D):.1f}" cy="{ya(pred(D, k)):.1f}" r="6" fill="none" stroke="{c}" stroke-width="2"/>')
            svg.add(f'<title>h{k}, D {D}: R = 1 value {pred(D, k):.4e}</title>')
        print(f"{k:>3} {D:>6} {s(D, k):11.3e} {pred(D, k):11.3e} {p(D, k):11.3e} {fl:>5}")
callout(svg, xa(20000), ya(s(20000, 19)), f"h19 at D 20000: {s(20000, 19):.1e} (floor)", dx=60, dy=44)
callout(svg, xa(20000), ya(pred(20000, 19)), f"h19, R = 1 value: {pred(20000, 19):.1e}", dx=-30, dy=-34)
legend(svg, WIDTH - 16, 96, [(f"h{k}", COLOR[k]) for k in KS])

# panel B
y2 = caption(svg, X, y + HA + 62, "R = [|s(D)| / |s(50000)|] / [p(D) / p(50000)] at the two lower far points",
             "1 = the shift falls with D as the patch's error does (the better value is the one nearest 1). Shaded: OK band 1/3 to 3. Dashed: BAD below 1/10 or above 10.")
xb, yb = axes(svg, X, y2, W, HB, (-0.5, 3.5), (1e-5, 1e3, "log"), "harmonic of the release", "R (log10 scale)",
              xfmt=lambda v: "", yfmt=lambda v: f"1e{int(round(lg(v)))}" if abs(lg(v) - round(lg(v))) < 1e-9 else "")
svg.add(f'<rect x="{X}" y="{yb(3):.1f}" width="{W}" height="{yb(1 / 3) - yb(3):.1f}" fill="{GRID}" opacity="0.8"/>')
for v in (0.1, 10):
    svg.add(f'<line x1="{X}" y1="{yb(v):.1f}" x2="{X + W}" y2="{yb(v):.1f}" stroke="{INK}" stroke-width="1" stroke-dasharray="4 3"/>')
for i, k in enumerate((13, 15, 17, 19)):
    svg.text(xb(i), y2 + HB + 15, f"h{k}", size=11, anchor="middle", tabular=True)
print(f"\n{'k':>3} {'R D 10000':>11} {'R D 20000':>11}")
for D, shape, c in ((10000, "circle", SERIES[0]), (20000, "square", SERIES[1])):
    pts = [(i, R(D, k), cells[(D, k)][2]) for i, k in enumerate((13, 15, 17, 19))]
    svg.add(f'<polyline points="{" ".join(f"{xb(i):.1f},{yb(v):.1f}" for i, v, _ in pts)}" fill="none" stroke="{c}" stroke-width="2"/>')
    for i, v, fl in pts:
        marker(svg, "triangle-down" if fl else shape, xb(i), yb(v), c,
               f"h{(13, 15, 17, 19)[i]}, D {D}: R {v:.3e}" + (" (shift at its floor: R is an upper bound)" if fl else ""))
for k in (13, 15, 17, 19):
    print(f"{k:>3} {R(10000, k):11.3e} {R(20000, k):11.3e}")
callout(svg, xb(3), yb(R(20000, 19)), f"h19: R at most {R(20000, 19):.1e} and {R(10000, 19):.1e}", dx=-190, dy=-30)
callout(svg, xb(0), yb(R(10000, 13)), f"h13: {R(10000, 13):.0f}, {R(20000, 13):.1f}", dx=70, dy=-14)
legend(svg, WIDTH - 16, y2 - 12, [("D 10000", SERIES[0]), ("D 20000", SERIES[1])])

height = footnote(svg, [f"patch_vs_shift.csv, patch_vs_shift.py, far_shifts.csv, far_shifts_D50000_0303.csv, raw I1146-mac {RAW_REV}"],
                  "runs: mm5 (D 20000, D 50000) and dh170 (D 10000); graph drawn on the Mac",
                  ["triangles pointing down: the shift sits at its D's floor, an upper bound only",
                   "p_k absolute scale failed check V (D 50000, h17): only its ratios across D are used"],
                  y2 + HB + 46, repo_url=REPO)
open(OUT, "w").write(svg.finish(height))
