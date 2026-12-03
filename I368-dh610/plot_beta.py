#!/usr/bin/env python3
"""beta(D) of the low-D family through the sonic closing (#368 step 1): python3 plot_beta.py REPO beta_scan.csv [-o beta_vs_D.svg]"""
import argparse
import csv
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument("repo")
ap.add_argument("csv")
ap.add_argument("-o", default=os.path.join(HERE, "beta_vs_D.svg"))
a = ap.parse_args()
sys.path.insert(0, os.path.join(a.repo, "hp"))
from data_graphs import GRID, INK_SOFT, SERIES, Svg, axes, callout, caption, footnote, host_specs, legend, marker  # noqa: E402

rows = list(csv.DictReader(open(a.csv)))
DSTAR = 3.04312
commit = subprocess.check_output(["git", "-C", a.repo, "rev-parse", "--short=8", "HEAD"], text=True).strip()
svg = Svg(940)
y = caption(svg, 60, 40, "Distance of the family's nearest singularity from the real τ axis, through the sonic closing",
            "β = decay of the centre slope's odd harmonics per harmonic (Im θ of the nearest singularity), stored double-double states at M 256 to 384")
y += 28
X, W, H = 100, 740, 380
xm, ym = axes(svg, X, y, W, H, (3.04, 3.105), (0, 0.06), "D", "β  (Im θ of the nearest singularity of the centre slope)",
              xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:g}")
svg.add(f'<line x1="{xm(DSTAR):.1f}" y1="{y:.1f}" x2="{xm(DSTAR):.1f}" y2="{y + H:.1f}" stroke="{INK_SOFT}" stroke-width="1" stroke-dasharray="4 3"/>')
svg.text(xm(DSTAR) + 5, y + 14, "D* = 3.04312, the sonic closing (LOW_D.md 17)", size=10)
d = f"M{xm(DSTAR):.1f},{ym(0):.1f} L{xm(3.105):.1f},{ym(0.057 * (3.105 - DSTAR)):.1f}"
svg.add(f'<path d="{d}" fill="none" stroke="{SERIES[-1]}" stroke-width="2" stroke-dasharray="6 4"/>')
best = {}
for r in rows:
    D, M = float(r["D"]), int(r["M"])
    if D not in best or M > best[D][0]:
        best[D] = (M, r)
pts = [(D, float(best[D][1]["beta_21_63"])) for D in sorted(best)]
svg.add('<path d="' + " ".join(("M" if i == 0 else "L") + f"{xm(D):.1f},{ym(b):.1f}" for i, (D, b) in enumerate(pts)) + f'" fill="none" stroke="{SERIES[0]}" stroke-width="2"/>')
for r in rows:
    D, M = float(r["D"]), int(r["M"])
    marker(svg, "square", xm(D), ym(float(r["beta_default"])), SERIES[1], f"D = {D}, M = {M}: β {float(r['beta_default']):.4f} (fit k 9 to the noise floor)")
for D, b in pts:
    marker(svg, "circle", xm(D), ym(b), SERIES[0], f"D = {D}, M = {best[D][0]}: β {b:.4f} (fit k 21 to 63)")
b0 = dict(pts)[min(dict(pts))]
callout(svg, xm(min(dict(pts))), ym(b0), f"β = {b0:.4f} at D = {min(dict(pts))}, no kink at D*", dx=60, dy=-70)
callout(svg, xm(3.09), ym(0.057 * (3.09 - DSTAR)), "a strip closing at D* would read this (planted)", dx=-30, dy=-55)
legend(svg, X + W, y - 12, [("β, window k 21–63 (highest M)", SERIES[0]), ("β, window to the noise floor (M 256, 320, 384)", SERIES[1]),
                            ("planted closing at D*", SERIES[-1])])
srcs = [f"hp/data/lowD_states, I945-win2/leg/states, I343-win2/states (raw); solver/lowD_spectrum.py at {commit}", "beta_scan.py, raw folder I368-dh610"]
height = footnote(svg, srcs, host_specs(), [], y + H + 50, "https://github.com/nmoinvaz/choptuik-large-d")
open(a.o, "w").write(svg.finish(height))
print("wrote", a.o)
