#!/usr/bin/env python3
"""#1156 stage 2: the vacuum guards' ratio to their dx 4e-4 value against D, per dx, with the 10% bar.

    python3 plot_s2_guards.py HP_DIR RUN_DIR DATA_COMMIT OUT_SVG

Reads RUN_DIR/g_D<D>_dx<dx>_bisect.jsonl (p358_evolve_v4.py --single=1e-10 on ell_collapse_dd.py); the ratio is
i1156_s2_verdict.py's (largest |dchi(0)/dt| over the dx 4e-4 guard's at the same D).
"""
import glob
import json
import os
import re
import sys

sys.path.insert(0, sys.argv[1])
from data_graphs import INK, SERIES, SHAPES, Svg, axes, callout, footnote, legend, marker  # noqa: E402

run, commit, out = sys.argv[2], sys.argv[3], sys.argv[4]
g = {}
for f in glob.glob(os.path.join(run, "g_D*_bisect.jsonl")):
    m = re.match(r"g_D([\d.]+)_dx([\d.e-]+)_bisect\.jsonl", os.path.basename(f))
    g[(float(m[1]), float(m[2]))] = json.loads(open(f).readline())["dchi_max"]
series = []
for dx in (2e-4, 1e-4):
    pts = sorted((D, v / g[(D, 4e-4)]) for (D, d), v in g.items() if d == dx)
    series.append((f"dx {dx:g}", pts))
svg = Svg(720)
svg.text(16, 24, "Stage 2's vacuum guards in double-double: all 13 inside the 10% bar, rising with D", size=14,
         fill=INK, weight="bold")
svg.text(16, 42, "largest |dχ(0)/dt| at A = 1e-10 over its value at dx 4e-4, same D; ell_collapse_dd.py under #358's "
         "driver", size=11)
x0, y0, w, h = 96, 70, 560, 300
xm, ym = axes(svg, x0, y0, w, h, (0, 32), (0.98, 1.12), "spacetime dimension D", "guard / guard at dx 4e-4",
              xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:.2f}")
svg.add(f'<rect x="{x0}" y="{ym(1.1):.1f}" width="{w}" height="{ym(0.98) - ym(1.1):.1f}" fill="{SERIES[2]}" '
        f'fill-opacity="0.15"/>')
svg.line(x0, ym(1.1), x0 + w, ym(1.1), SERIES[2])
svg.text(x0 + 8, ym(1.1) - 6, "bar: within 10% of dx 4e-4", size=10)
for i, (name, pts) in enumerate(series):
    if len(pts) > 1:
        path = " ".join(f"{'M' if j == 0 else 'L'}{xm(px):.1f} {ym(py):.1f}" for j, (px, py) in enumerate(pts))
        svg.add(f'<path d="{path}" fill="none" stroke="{SERIES[i]}" stroke-width="2"/>')
    for px, py in pts:
        marker(svg, SHAPES[i], xm(px), ym(py), SERIES[i], f"{name}: D {px:g}, ratio {py:.4f}")
D1, r1 = series[1][1][-1]
callout(svg, xm(D1), ym(r1), f"D {D1:.2f}, dx 1e-4: {r1:.4f}", dx=-150, dy=-10)
legend(svg, x0 + w, y0 + h + 58, [(n, SERIES[i]) for i, (n, _) in enumerate(series)])
hgt = footnote(svg, [f"choptuik-large-d-raw {commit[:8]} I1156-macm3/stage2/runs/g_D*_bisect.jsonl"],
               "computed on macbook-air-m3 (Apple M3) and dh170-fedora (dx 1e-4), l = 0, width 1, eps 0.5, CFL 0.3",
               [], y0 + h + 70)
open(out, "w").write(svg.finish(hgt))
print("wrote", out)
