#!/usr/bin/env python3
"""beyn_noise.svg: the Beyn residue in double-double drowns in rounding once the matrix has a junk ladder (#542).

Reads final/beyn_planted_{clean,ladder,real}.json (beyn_planted.py: one planted zero, N = 8 nodes on a circle of radius 1, circle
around the zero and a circle with no zero inside, eps 0 = pure double-double rounding). Per matrix: x = the largest |S^-1 b| over
the nodes, y = |x_est| of the zero-free circle, which is the quadrature plus rounding floor; the signal is |x_est| of the circle
around the zero. Standard library only; primitives from choptuik-large-d hp/data_graphs.py.

    python3 plot_beyn_noise.py <dir with the three json> <path to choptuik-large-d/hp> <out.svg> <raw commit of the jsons>
"""
import json
import math
import os
import sys

DIR, HP, OUT, RAW_REV = sys.argv[1:5]
sys.path.insert(0, HP)
from data_graphs import GRID, INK, INK_SOFT, SERIES, Svg, axes, better_hint, callout, caption, footnote, legend, marker  # noqa: E402

REPO = "https://github.com/nmoinvaz/choptuik-large-d"
WIDTH, X, W, H = 900, 96, 690, 340
EPS_DD = 1e-32
CASES = (("clean", "synthetic, no junk"), ("ladder", "synthetic, junk ladder to 4e-17"), ("real", "real D 55 matrix at λ = 1.7, M 48"))
rows = []
for k, name in CASES:
    d = json.load(open(os.path.join(DIR, f"beyn_planted_{k}.json")))
    r = d["rows"][0]
    assert r["eps"] == 0.0
    rows.append(dict(kind=k, name=name, sigma=d["sigma_min"], zmax=r["zmax"], floor=r["norm_floor"], signal=r["norm_signal"],
                     cos_dev=r["cos_dev"]))

svg = Svg(WIDTH)
svg.text(16, 28, "Beyn's residue in double-double: junk drowns the signal", size=15, fill=INK, weight="bold")
y = caption(svg, X, 58, "Noise floor of the contour sum against the largest |S⁻¹b| on the contour",
            "One planted zero, 8 nodes, double-double solves, no added noise. Signal = |x_est| around the zero.")
# Both axes are log10 on a linear frame (the shared log axis draws three ticks per decade, too many over 30 decades).
L = math.log10
xlo, xhi, ylo, yhi = 0.0, 30.0, -6.0, 28.0
xm, ym = axes(svg, X, y, W, H, (xlo, xhi), (ylo, yhi), "largest |S⁻¹ b| over the nodes (junk size, powers of ten)",
              "|x_est| of the circle with no zero inside (powers of ten)", xfmt=lambda v: f"1e{v:.0f}", yfmt=lambda v: f"1e{v:.0f}")
better_hint(svg, X, y, W, H, "right", label="better", reverse=True)

sig = next(r for r in rows if r["kind"] == "clean")["signal"]
svg.add(f'<line x1="{X}" y1="{ym(L(sig)):.1f}" x2="{X + W}" y2="{ym(L(sig)):.1f}" stroke="{SERIES[-1]}" stroke-width="1.6" '
        f'stroke-dasharray="6 4"/>')
svg.text(X + 6, ym(L(sig)) - 6, f"signal {sig:.2f}", size=11, fill=INK_SOFT)
a0, b0 = (ylo - L(EPS_DD)) / 2, xhi                          # guide: floor = eps (|S^-1 b|)^2, clipped to the frame
svg.add(f'<polyline points="{xm(a0):.1f},{ym(ylo):.1f} {xm(b0):.1f},{ym(L(EPS_DD) + 2 * b0):.1f}" fill="none" stroke="{INK_SOFT}" '
        f'stroke-width="1.4" stroke-dasharray="2 3"/>')
svg.text(xm(21), ym(L(EPS_DD) + 42) + 16, "1e-32 × (junk)²", size=11, fill=INK_SOFT, anchor="start")

for i, r in enumerate(rows):
    marker(svg, "circle", xm(L(r["zmax"])), ym(L(r["floor"])), SERIES[i],
           f"{r['name']}: max |S^-1 b| {r['zmax']:.2g}, floor {r['floor']:.2g}, signal {r['signal']:.2g}, 1-|cos| {r['cos_dev']:.1e}")
legend(svg, WIDTH - 16, 96, [(r["name"], SERIES[i]) for i, r in enumerate(rows)])
real = rows[-1]
callout(svg, xm(L(real["zmax"])), ym(L(real["floor"])), f"{real['floor']:.1e}, {real['floor'] / sig:.0e}× the signal", dx=-150, dy=18)
lad = rows[1]
callout(svg, xm(L(lad["zmax"])), ym(L(lad["floor"])), f"1 − |cos| = {lad['cos_dev']:.1e}", dx=-90, dy=-34)

print("kind    sigma_min  max|S^-1 b|  floor     signal    1-|cos|")
for r in rows:
    print(f"{r['kind']:7s} {r['sigma']:.1e}  {r['zmax']:.2e}   {r['floor']:.2e}  {r['signal']:.2e}  {r['cos_dev']:.1e}")
height = footnote(svg, ["final/beyn_planted_{clean,ladder,real}.json, beyn_planted.py, raw I542-dh170 " + RAW_REV],
                  "dh170-fedora, Intel i7-7700, 8 threads",
                  ["clean floor is trapezoid aliasing, (1/3)^8 = 1.5e-4, not rounding",
                   "one planted pencil and one probe per matrix; guide uses 1e-32 for dd rounding"],
                  y + H + 46, repo_url=REPO)
open(OUT, "w").write(svg.finish(height))
