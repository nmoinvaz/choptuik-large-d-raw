#!/usr/bin/env python3
"""#1156 stage 1: the two graphs of the diagnosis, from summary/vac_runs.csv.

    python3 plot_i1156.py HP_DIR SUMMARY_DIR DATA_COMMIT OUT_DIR

HP_DIR holds the code repository's hp/data_graphs.py. DATA_COMMIT is the raw-data commit that holds vac_runs.csv (for
the footnotes). Writes OUT_DIR/refine.svg (the guard's g over its dx 4e-4 value against the resolution 1/dx, per code
variant; the gate's 10% band shaded) and OUT_DIR/noise.svg (g at D 30.068824, dx 2e-4, against the level of planted
noise, per step and once at t = 0, with the rounding-only run and the converged value as lines).
"""
import csv
import math
import os
import sys

sys.path.insert(0, sys.argv[1])
import data_graphs  # noqa: E402
from data_graphs import INK, INK_SOFT, SERIES, SHAPES, Svg, axes, callout, footnote, legend, marker  # noqa: E402


_ticks125 = data_graphs.nice_log_ticks


def decades(lo, hi):  # log ticks at whole decades only, every second one past 8 decades; 1-2-5 under 2 decades
    e0, e1 = math.ceil(math.log10(lo) - 1e-9), math.floor(math.log10(hi) + 1e-9)
    if e1 - e0 < 2:
        return _ticks125(lo, hi)
    step = 2 if e1 - e0 > 8 else 1
    return [10.0 ** e for e in range(e0, e1 + 1) if (e - e0) % step == 0]


data_graphs.nice_log_ticks = decades

summ, commit, out = sys.argv[2], sys.argv[3], sys.argv[4]
os.makedirs(out, exist_ok=True)
runs = {r["tag"]: r for r in csv.DictReader(open(os.path.join(summ, "vac_runs.csv")))}
g = {k: float(v["g"]) for k, v in runs.items()}
src = f"choptuik-large-d-raw {commit[:8]} I1156-macm3/summary/vac_runs.csv"
machine = "computed on macbook-air-m3 (Apple M3), ell_collapse.py l = 0, A = 1e-10, t = 7"


def pow10(v):
    e = round(math.log10(v))
    return f"1e{e}" if abs(v - 10 ** e) < 1e-9 * v else f"{v:g}"


# 1. refinement
svg = Svg(720)
svg.text(16, 24, "Near-vacuum guard against resolution: no cure tried converges at D 30", size=14, fill=INK, weight="bold")
svg.text(16, 42, "g = max |dχ(0)/dt| / A over its value at dx 4e-4, per code variant; converged runs stay in the shaded 10% band", size=11)
x0, y0, w, h = 96, 70, 560, 300
series = [("unmodified, D 20.04", ["D20_dx4e-4_main", "D20_dx2e-4_main", "D20_dx1e-4_main"]),
          ("unmodified, D 30.07", ["D30_dx4e-4_main", "D30_dx2e-4_main", "D30_dx1e-4_main"]),
          ("dissipation eps 0.9, D 30.07", ["D30_dx4e-4_eps0.9", "D30_dx2e-4_eps0.9", "D30_dx1e-4_eps0.9"]),
          ("centre closure F3, D 30.07 (covers unmodified)", ["D30_dx4e-4_F3", "D30_dx2e-4_F3", "D30_dx1e-4_F3"]),
          ("smoother data (width 2), D 30.07", ["D30_dx4e-4_w2", "D30_dx2e-4_w2", "D30_dx1e-4_w2"])]
xm, ym = axes(svg, x0, y0, w, h, (2000, 12000, "log"), (0.5, 1e11, "log"), "resolution 1/dx (grid points per unit of x)",
              "g / g at dx 4e-4", xfmt=lambda v: f"{v:g}", yfmt=pow10)
svg.add(f'<rect x="{x0}" y="{ym(1.1):.1f}" width="{w}" height="{ym(0.9) - ym(1.1):.1f}" fill="{SERIES[2]}" fill-opacity="0.18"/>')
svg.text(xm(6000), ym(1.1) - 14, "gate band: within 10% of dx 4e-4", size=10)
for i, (name, tags) in enumerate(series):
    pts = [(1 / float(runs[t]["dx"]), g[t] / g[tags[0]]) for t in tags]
    path = " ".join(f"{'M' if j == 0 else 'L'}{xm(px):.1f} {ym(py):.1f}" for j, (px, py) in enumerate(pts))
    svg.add(f'<path d="{path}" fill="none" stroke="{SERIES[i]}" stroke-width="2"/>')
    for px, py in pts:
        marker(svg, SHAPES[i], xm(px), ym(py), SERIES[i], f"{name}: 1/dx {px:g}, ratio {py:.4g}")
p = (1 / float(runs["D30_dx1e-4_main"]["dx"]), g["D30_dx1e-4_main"] / g["D30_dx4e-4_main"])
callout(svg, xm(p[0]), ym(p[1]), f"×{p[1]:.1e}: rounding noise focused at r = 0", dx=-30, dy=26)
items = [(s[0], SERIES[i]) for i, s in enumerate(series)]
legend(svg, x0 + w, y0 + h + 58, items[:3])
legend(svg, x0 + w, y0 + h + 76, items[3:])
hgt = footnote(svg, [src], machine, [], y0 + h + 88)
open(os.path.join(out, "refine.svg"), "w").write(svg.finish(hgt))

# 2. planted noise
svg = Svg(720)
svg.text(16, 24, "Planted noise at D 30.07, dx 2e-4: relative noise of 1e-15 per step already swamps the signal", size=14, fill=INK, weight="bold")
svg.text(16, 42, "g against the relative noise level eta, per step (rounding-like) and once at t = 0; lines: rounding only and dx 4e-4", size=11)
x0, y0, w, h = 96, 70, 560, 300
xm, ym = axes(svg, x0, y0, w, h, (1e-16, 1e-9, "log"), (1e3, 1e14, "log"), "planted relative noise eta",
              "g = max |dχ(0)/dt| / A", xfmt=pow10, yfmt=pow10)
for v, label in ((g["D30_dx2e-4_main"], "rounding only (no planted noise)"), (g["D30_dx4e-4_main"], "dx 4e-4 (converged)")):
    svg.add(f'<line x1="{x0}" y1="{ym(v):.1f}" x2="{x0 + w}" y2="{ym(v):.1f}" stroke="{INK_SOFT}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    svg.text(x0 + w - 6, ym(v) - 5, f"{label}: {v:.3g}", size=10, anchor="end")
ser = [("per step (copy matter_noise)", [("D30_dx2e-4_step1e-15", 1e-15), ("D30_dx2e-4_step1e-14", 1e-14), ("D30_dx2e-4_step1e-13", 1e-13)]),
       ("once at t = 0", [("D30_dx2e-4_noise1e-14", 1e-14), ("D30_dx2e-4_noise1e-12", 1e-12), ("D30_dx2e-4_noise1e-10", 1e-10)])]
for i, (name, pts) in enumerate(ser):
    path = " ".join(f"{'M' if j == 0 else 'L'}{xm(e):.1f} {ym(g[t]):.1f}" for j, (t, e) in enumerate(pts))
    svg.add(f'<path d="{path}" fill="none" stroke="{SERIES[i]}" stroke-width="2"/>')
    for t, e in pts:
        st = runs[t]["status"]
        marker(svg, SHAPES[i], xm(e), ym(g[t]), SERIES[i], f"{name}: eta {e:g}, g {g[t]:.3g}, status {st}")
t = "D30_dx2e-4_step1e-15"
callout(svg, xm(1e-15), ym(g[t]), f"eta 1e-15 per step: g {g[t]:.1e}", dx=40, dy=46)
legend(svg, x0 + w, y0 + h + 58, [(s[0], SERIES[i]) for i, s in enumerate(ser)])
hgt = footnote(svg, [src, "the eta 1e-13 per-step run collapsed (status 2)"], machine, [], y0 + h + 70)
open(os.path.join(out, "noise.svg"), "w").write(svg.finish(hgt))
print("wrote", os.path.join(out, "refine.svg"), os.path.join(out, "noise.svg"))
