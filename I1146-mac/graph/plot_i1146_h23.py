#!/usr/bin/env python3
"""i1146_h23.svg: |Delta shift| of the M 48 releases h13 to h23 at the three far points (#1146, live_0303c/h23_outer0.py).
D 50000's h23 ran after the stop rule said stop after h21. Triangles mark a shift at its D's floor: h19, h21 and h23 at D 10000 and D 20000, whose
shifts are the three largest of that D's tail with random signs (an upper bound on the shift of each).
Standard library only; the primitives are data_graphs.py, vendored in choptuik-large-d hp/ (pass that directory).

    python3 plot_i1146_h23.py far_shifts.csv live_0303c/far_shifts_D50000_0303c.csv <path to choptuik-large-d/hp> out.svg <raw commit>
"""
import csv
import math
import sys

CSVLO, CSV50, HP, OUT, RAW_REV = sys.argv[1:6]
sys.path.insert(0, HP)
from data_graphs import INK, SERIES, Svg, axes, better_hint, callout, caption, footnote, legend, marker  # noqa: E402

REPO = "https://github.com/nmoinvaz/choptuik-large-d"
WIDTH, X, W, H = 900, 96, 690, 340
FAR = (10000, 20000, 50000)
KS = (13, 15, 17, 19, 21, 23)
SHAPE = {10000: "circle", 20000: "square", 50000: "diamond"}
COLOR = {10000: SERIES[0], 20000: SERIES[1], 50000: SERIES[2]}

s = {}
for path in (CSVLO, CSV50):
    for r in csv.DictReader(open(path)):
        if r["M"] == "48" and int(r["D"]) in FAR:
            s[(int(r["D"]), int(r["harm"]))] = abs(float(r["shift"]))
lg = math.log10
ks = {D: [k for k in KS if (D, k) in s] for D in FAR}
if (50000, 23) not in s:
    raise SystemExit("h23 at D 50000 is missing: pass the CSV of live_0303c")

svg = Svg(WIDTH)
lo = (min(s[(20000, k)] for k in (19, 21, 23)), max(s[(20000, k)] for k in (19, 21, 23)))
svg.text(16, 28, f"At D 50000 h23's shift is {s[(50000, 23)]:.1e}, {s[(50000, 23)] / s[(50000, 21)]:.1f} times h21's "
         f"and {s[(50000, 23)] / lo[1]:.0f} to {s[(50000, 23)] / lo[0]:.0f} times D 20000's h19-h23 range", size=15, fill=INK, weight="bold")
y = caption(svg, X, 58, "|Delta shift| of the M 48 release at each harmonic, three far points",
            "taken + pending - carried, absolute value. Triangles: at the D's floor (an upper bound). D 50000 h21 and h23 are not marked: its floor is not established.")
xa, ya = axes(svg, X, y, W, H, (-0.5, len(KS) - 0.5), (1e-33, 1e-15, "log"), "harmonic of the release", "|Delta shift| (log10 scale)",
              xfmt=lambda v: "", yfmt=lambda v: f"1e{int(round(lg(v)))}" if abs(lg(v) - round(lg(v))) < 1e-9 and round(lg(v)) % 3 == 0 else "")
better_hint(svg, X, y, W, H, "right", label="smaller", reverse=True)
for i, k in enumerate(KS):
    svg.text(xa(i), y + H + 15, f"h{k}", size=11, anchor="middle", tabular=True)
print(f"{'D':>6} {'k':>3} {'|shift|':>11} {'floor':>5}")
for D in FAR:
    c = COLOR[D]
    pts = [(KS.index(k), s[(D, k)]) for k in ks[D]]
    svg.add(f'<polyline points="{" ".join(f"{xa(i):.1f},{ya(v):.1f}" for i, v in pts)}" fill="none" stroke="{c}" stroke-width="2"/>')
    for k in ks[D]:
        fl = D != 50000 and k >= 19
        marker(svg, "triangle-down" if fl else SHAPE[D], xa(KS.index(k)), ya(s[(D, k)]), c,
               f"D {D}, h{k}: |shift| {s[(D, k)]:.4e}" + (" (at its D's floor: upper bound)" if fl else ""))
        print(f"{D:>6} {k:>3} {s[(D, k)]:11.4e} {int(fl):>5}")
callout(svg, xa(3), ya(s[(50000, 19)]), f"D 50000, h19: {s[(50000, 19)]:.1e}", dx=-20, dy=-34)
callout(svg, xa(4), ya(s[(50000, 21)]), f"D 50000, h21: {s[(50000, 21)]:.1e}", dx=-12, dy=22)
callout(svg, xa(5), ya(s[(50000, 23)]), f"D 50000, h23: {s[(50000, 23)]:.1e}", dx=-60, dy=-40)
legend(svg, WIDTH - 16, 96, [(f"D {D}", COLOR[D]) for D in FAR])
print(f"\nD 20000 h19-h23 range {lo[0]:.4e} to {lo[1]:.4e}; D 50000 h23 {s[(50000, 23)]:.4e}, h21 {s[(50000, 21)]:.4e}, h19 {s[(50000, 19)]:.4e}")

height = footnote(svg, [f"far_shifts.csv, far_shifts_D50000_0303c.csv, raw I1146-mac {RAW_REV}"],
                  "runs: mm5 (D 20000, 50000), dh170 (D 10000)",
                  ["triangles pointing down: the shift sits at its D's floor, an upper bound only",
                   "absolute values: the signs of the floor shifts differ"],
                  y + H + 46, repo_url=REPO)
open(OUT, "w").write(svg.finish(height))
