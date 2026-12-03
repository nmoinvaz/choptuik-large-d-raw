#!/usr/bin/env python3
"""#1156 stage 2 and follow-up (b): rule R's error against dx at D 24.07972 and 30.068824, width 0.5 and width 1, with
the bar 0.1.

    python3 plot_s2b.py HP_DIR S2_VERDICT S2B_CSV DATA_COMMIT OUT_SVG

Reads S2_VERDICT/s2_jobs.csv (stage 2's jobs) and S2B_CSV (summary/s2b.csv, the width-0.5 jobs at dx 1e-4).
"""
import csv
import math
import os
import sys

sys.path.insert(0, sys.argv[1])
import data_graphs  # noqa: E402
from data_graphs import INK, SERIES, SHAPES, Svg, axes, callout, footnote, legend, marker  # noqa: E402

vdir, s2b, commit, out = sys.argv[2:6]
pts = {}
for r in list(csv.DictReader(open(os.path.join(vdir, "s2_jobs.csv")))) + list(csv.DictReader(open(s2b))):
    D, dx, w = float(r["D"]), float(r["dx"]), float(r["width"])
    if D > 24 and r.get("ruleR_err") not in (None, "", "nan"):
        pts.setdefault((D, w), {})[dx] = float(r["ruleR_err"])
KINDS = [((24.07972, 0.5), "D 24.08, width 0.5"), ((30.068824, 0.5), "D 30.07, width 0.5"),
         ((24.07972, 1.0), "D 24.08, width 1"), ((30.068824, 1.0), "D 30.07, width 1")]
data_graphs.nice_log_ticks = lambda lo, hi: [1e-4, 2e-4, 4e-4]
svg = Svg(720)
svg.text(16, 24, "Width 0.5 at D 24–30: rule R's miss shrinks from dx 2e-4 to 1e-4 but stays above the bar", size=14,
         fill=INK, weight="bold")
svg.text(16, 42, "rule R − Δ(D) per job, double-double; shaded: the bar ±0.1; width 1 for comparison", size=11)
x0, y0, w, h = 96, 70, 560, 300
xm, ym = axes(svg, x0, y0, w, h, (0.85e-4, 4.7e-4, "log"), (-0.25, 0.25), "grid spacing dx",
              "rule R − Δ", xfmt=lambda v: f"{v:.0e}".replace("e-0", "e-"), yfmt=lambda v: f"{v:+.2f}" if v else "0")
svg.add(f'<rect x="{x0}" y="{ym(0.1):.1f}" width="{w}" height="{ym(-0.1) - ym(0.1):.1f}" fill="{SERIES[2]}" '
        f'fill-opacity="0.12"/>')
svg.text(x0 + w - 8, ym(0.1) - 6, "bar ±0.1", size=10, anchor="end")
for i, (k, lab) in enumerate(KINDS):
    s = sorted(pts.get(k, {}).items())
    off = (i - 1.5) * 10
    path = " ".join(f"{'M' if j == 0 else 'L'}{xm(dx) + off:.1f} {ym(v):.1f}" for j, (dx, v) in enumerate(s))
    dash = "" if k[1] == 0.5 else ' stroke-dasharray="4 3"'
    svg.add(f'<path d="{path}" fill="none" stroke="{SERIES[i]}" stroke-width="2"{dash}/>')
    for dx, v in s:
        marker(svg, SHAPES[i], xm(dx) + off, ym(v), SERIES[i], f"{lab}, dx {dx:.0e}: rule R − Δ {v:+.4f}")
v24 = pts[(24.07972, 0.5)][1e-4]
callout(svg, xm(1e-4) - 15, ym(v24), f"dx 1e-4: {v24:+.4f} (D 24.08), {pts[(30.068824, 0.5)][1e-4]:+.4f} (D 30.07)",
        dx=40, dy=-40)
legend(svg, x0 + w, y0 + h + 58, [(lab, SERIES[i]) for i, (_, lab) in enumerate(KINDS)])
hgt = footnote(svg, [f"choptuik-large-d-raw {commit[:8]} I1156-macm3/stage2/verdict/s2_jobs.csv, "
                     "summary/s2b.csv (code/s2b_check.py)"],
               "macbook-air-m3, dh170-fedora, dh370-fedora; l = 0, eps 0.5, CFL 0.3, ell_collapse_dd.py 5c5b7b30",
               [], y0 + h + 70)
open(out, "w").write(svg.finish(hgt))
print("wrote", out)
