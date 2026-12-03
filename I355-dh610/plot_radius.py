#!/usr/bin/env python3
"""The M = 7 zero's error estimate against the matching radius xi1 (#355): numbers transcribed from proof/B_tail_M7.md section 2, with their
sources, in radius_estimates.csv. No new computation.   python3 plot_radius.py REPO radius_estimates.csv [-o radius_estimates.svg]"""
import argparse
import csv
import math
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument("repo")
ap.add_argument("csv")
ap.add_argument("-o", default=os.path.join(HERE, "radius_estimates.svg"))
a = ap.parse_args()
sys.path.insert(0, os.path.join(a.repo, "hp"))
from data_graphs import GRID, INK_SOFT, SERIES, Svg, axes, callout, caption, footnote, host_specs, legend, marker  # noqa: E402

rows = list(csv.DictReader(open(a.csv)))
commit = subprocess.check_output(["git", "-C", a.repo, "rev-parse", "--short=8", "HEAD"], text=True).strip()
svg = Svg(940)
y = caption(svg, 60, 40, "Where the M = 7 zero can be compared across matching radii",
            "error estimate of the zero in A against ξ₁ (Lemma R: the zero does not depend on ξ₁); the radius test reads below the bar of 3×10⁻⁵")
y += 28
X, W, H = 100, 740, 380
ylo, yhi = -6.0, -1.5
sup = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
tick = lambda v: "10" + str(int(round(v))).translate(sup)
xm, ym0 = axes(svg, X, y, W, H, (0.135, 0.165), (ylo, yhi), "matching radius ξ₁", "error estimate of the zero in A (log scale)",
               xfmt=lambda v: f"{v:g}", yfmt=tick)
ym = lambda v: ym0(math.log10(v))
for e in range(int(ylo), int(yhi) + 1):
    svg.line(X, ym0(e), X + W, ym0(e), GRID)
svg.add(f'<line x1="{X}" y1="{ym(3e-5):.1f}" x2="{X + W}" y2="{ym(3e-5):.1f}" stroke="{INK_SOFT}" stroke-width="1" stroke-dasharray="4 3"/>')
svg.text(X + W - 4, ym(3e-5) - 5, "bar 3×10⁻⁵ (#981, #989)", size=10, anchor="end")
kinds = {"noise estimate (perturbed starts)": (SERIES[0], "circle"), "standard error (8+8+8 sampled solves)": (SERIES[1], "diamond")}
for r in rows:
    x = float(r["xi1"])
    if r["kind"] == "refused":
        marker(svg, "triangle-down", xm(x), ym0(yhi) + 14, SERIES[-1], f"ξ₁ = {x}: {r['reading']} ({r['issue']})")
        svg.text(xm(x), ym0(yhi) + 34, "refused", size=10, anchor="middle")
    else:
        col, shape = kinds[r["kind"]]
        marker(svg, shape, xm(x), ym(float(r["value"])), col, f"ξ₁ = {x}: {r['value']} ({r['reading']}; {r['issue']})")
callout(svg, xm(0.145), ym(9.1e-6), "0.145: 9.1×10⁻⁶ sampled, 1.9×10⁻⁴ from #989", dx=25, dy=34)
callout(svg, xm(0.15), ym(1.6e-6), "0.15: 1.6×10⁻⁶ to 9.9×10⁻⁶", dx=55, dy=-4)
legend(svg, X + W, y - 12, [("noise estimate over perturbed starts", SERIES[0]), ("standard error over sampled solves (#1002)", SERIES[1]),
                            ("no solve reaches the |r₃| bar (refused)", SERIES[-1])])
srcs = ["proof/B_tail_M7.md section 2 at " + commit + " (#964–#1004), transcribed in radius_estimates.csv with each source", "plot_radius.py, raw folder I355-dh610"]
height = footnote(svg, srcs, host_specs(), [], y + H + 60, "https://github.com/nmoinvaz/choptuik-large-d")
open(a.o, "w").write(svg.finish(height))
print("wrote", a.o)
