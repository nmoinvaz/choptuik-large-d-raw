#!/usr/bin/env python3
"""i1146_shifts.svg: the Delta shift of each M 48 harmonic release at the far points D 10000, 20000 and 50000 (#1146).

Per stage n (13, 15, ...): |shift| = |taken + pending - carried|, from far_shifts.csv (release_shifts.py) for D 10000 and
D 20000 and from far_shifts_D50000_0203b.csv (the same script on the live D 50000 release logs) for D 50000, whose h17 has
released. D 50000's h17 carries two marks of a different kind: the pre-registered band of its bookkept shift (comment
7349713087; rings joined by a line) and the limit of stop rule (b), RHO_PRE times the shift of the stage before.
Standard library only; the primitives are data_graphs.py, vendored in choptuik-large-d hp/ (pass that directory).

    python3 plot_i1146_shifts.py far_shifts.csv far_shifts_D50000_0203b.csv <path to choptuik-large-d/hp> out.svg <raw commit>
"""
import csv
import json
import math
import sys

CSV, CSV50, HP, OUT, RAW_REV = sys.argv[1:6]
sys.path.insert(0, HP)
from data_graphs import (GRID, INK, INK_SOFT, SERIES, SURFACE, Svg, axes, better_hint, callout, caption, footnote,  # noqa: E402
                         legend, marker)

REPO = "https://github.com/nmoinvaz/choptuik-large-d"
WIDTH, X, W, H = 900, 96, 690, 330
BAND = (4.9e-26, 1.23e-25)  # comment 7349713087, h17's bookkept shift at D 50000 (sizes)
RHO_PRE = 4.8758e-02  # stop_rule_D10000.log, h17: the larger fall of D 10000 and D 20000, which D 50000 is judged by

rows = {}
for path, Ds in ((CSV, ("10000", "20000")), (CSV50, ("50000",))):
    for r in csv.DictReader(open(path)):
        if r["M"] == "48" and r["D"] in Ds and r["outcome"] in ("released", "floor"):
            rows[(int(r["D"]), int(r["harm"]))] = float(r["shift"])
limit = RHO_PRE * abs(rows[(50000, 15)])
meas = rows[(50000, 17)]

idx = lambda n: (n - 13) // 2
lg = lambda v: math.log10(abs(v))
svg = Svg(WIDTH)
svg.text(16, 28, "Delta shift per harmonic release at the far points; D 50000's h17 is above rule (b)'s limit",
         size=15, fill=INK, weight="bold")
y = caption(svg, X, 58, "|Delta shift| of each M 48 harmonic release",
            "taken + pending − carried per release; rule (b) limit at h17 is 0.0488 times the stage before.")
xm, ym = axes(svg, X, y, W, H, (-0.5, 5.5), (-33, -16), "harmonic of the release", "|Delta shift| (log10 scale)",
              xfmt=lambda v: "",
              yfmt=lambda v: f"1e{int(round(v))}")
better_hint(svg, X, y, W, H, "right", label="smaller", reverse=True)
for i in range(6):  # one tick per stage; the frame's own ticks fall on every second one
    svg.line(xm(i), y, xm(i), y + H, GRID)
    svg.text(xm(i), y + H + 15, f"h{13 + 2 * i}", size=11, anchor="middle", tabular=True)

names = (("D 10000", 10000, SERIES[0], "circle"), ("D 20000", 20000, SERIES[1], "square"),
         ("D 50000", 50000, SERIES[2], "diamond"))
print(f"{'D':>6} {'stage':>6} {'|shift|':>11}")
for name, D, color, shape in names:
    pts = sorted((n, v) for (d, n), v in rows.items() if d == D and v != 0)
    svg.add(f'<polyline points="{" ".join(f"{xm(idx(n)):.1f},{ym(lg(v)):.1f}" for n, v in pts)}" fill="none" '
            f'stroke="{color}" stroke-width="2"/>')
    for n, v in pts:
        marker(svg, shape, xm(idx(n)), ym(lg(v)), color, f"{name}, h{n}: {v:+.3e}")
        print(f"{D:>6} {'h' + str(n):>6} {abs(v):11.3e}")

bx = xm(idx(17))
b_lo, b_hi = ym(lg(BAND[0])), ym(lg(BAND[1]))
svg.line(bx, b_lo, bx, b_hi, SERIES[2], 2)
for v in BAND:
    svg.add(f'<circle cx="{bx:.1f}" cy="{ym(lg(v)):.1f}" r="5.5" fill="{SURFACE}" stroke="{SERIES[2]}" stroke-width="2.5"/>')
    svg.add(f'<title>D 50000 h17, pre-registered bookkept shift band end {-v:+.3e}</title>')
marker(svg, "diamond", bx, ym(lg(meas)), SERIES[2], f"D 50000, h17: {meas:+.4e}")
ly = ym(lg(limit))
svg.add(f'<line x1="{bx - 12:.1f}" y1="{ly:.1f}" x2="{bx + 40:.1f}" y2="{ly:.1f}" stroke="{INK}" stroke-width="1.5" stroke-dasharray="4 3"/>')
svg.add(f'<title>stop rule (b) limit at h17, {RHO_PRE} times |D 50000 h15 shift|: {limit:.4e}</title>')
svg.text(bx + 44, ly + 14, f"rule (b) limit {limit:.2e}", size=11, fill=INK)
svg.text(bx + 14, b_hi + 4, f"pre-registered band {BAND[0]:.1e} to {BAND[1]:.2e}", size=11, fill=INK)
callout(svg, bx, ym(lg(meas)), f"D 50000 h17, released: {abs(meas):.2e}", dx=60, dy=60)
print(f"{50000:>6} {'h17 band':>9} {BAND[0]:11.3e} to {BAND[1]:.3e}; rule (b) limit {limit:.4e}; measured {abs(meas):.4e}"
      f" is {'above' if abs(meas) > limit else 'within'} the limit by {abs(meas) / limit - 1:+.1%}")

legend(svg, WIDTH - 16, 96, [(n, c) for n, _, c, _ in names])
height = footnote(svg, [f"far_shifts.csv (D 10000, D 20000), far_shifts_D50000_0203b.csv (D 50000, live logs), release_shifts.py, raw I1146-mac {RAW_REV}"],
                  "runs: mm5 (D 20000, D 50000) and dh170 (D 10000); graph drawn on the Mac",
                  ["h19-h23 at D 10000 and 20000 are 1e-29 to 1e-32 and change sign: magnitudes shown"],
                  y + H + 46, repo_url=REPO)
open(OUT, "w").write(svg.finish(height))
