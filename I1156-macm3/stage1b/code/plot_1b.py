#!/usr/bin/env python3
"""#1156 stage 1b: the guard against resolution in double-double and in float64, from ell_vac_dd.py's records.

    python3 plot_1b.py HP_DIR STAGE1B_RUNS DATA_COMMIT OUT_DIR

HP_DIR holds the code repository's hp/data_graphs.py; DATA_COMMIT is the raw-data commit that holds the records.
Draws g / g(dx 4e-4) against 1/dx per arithmetic and D, with the gate's 10% band: OUT_DIR/refine_1b.svg (float64 and
double-double, log scale) and OUT_DIR/refine_1b_dd.svg (double-double only, linear scale).
"""
import json
import math
import os
import sys

sys.path.insert(0, sys.argv[1])
import data_graphs  # noqa: E402
from data_graphs import INK, SERIES, SHAPES, Svg, axes, callout, footnote, legend, marker  # noqa: E402

runs, commit, outdir = sys.argv[2], sys.argv[3], sys.argv[4]
_ticks125 = data_graphs.nice_log_ticks


def ticks(lo, hi):  # whole decades, every second past 8; 1-2-5 under 2 decades
    e0, e1 = math.ceil(math.log10(lo) - 1e-9), math.floor(math.log10(hi) + 1e-9)
    if e1 - e0 < 2:
        return _ticks125(lo, hi)
    step = 2 if e1 - e0 > 8 else 1
    return [10.0 ** e for e in range(e0, e1 + 1) if (e - e0) % step == 0]


data_graphs.nice_log_ticks = ticks


def pow10(v):
    e = round(math.log10(v))
    return f"1e{e}" if abs(v - 10 ** e) < 1e-9 * v else f"{v:g}"


def rec(name):
    p = os.path.join(runs, name + ".json")
    return json.load(open(p)) if os.path.exists(p) else None


series = []
for ar, D, label in (("f64", "D30", "float64, D 30.07"), ("f64", "D40", "float64, D 40.02"),
                     ("dd", "D30", "double-double, D 30.07"), ("dd", "D40", "double-double, D 40.02"),
                     ("dd", "D60", "double-double, D 60.00")):
    rs = [rec(f"{ar}_{D}_dx{dx}") for dx in ("4e-4", "2e-4", "1e-4")]
    rs = [r for r in rs if r and r["status"] == 0]
    if len(rs) >= 2:
        series.append((label, [(1 / r["dx"], r["g"] / rs[0]["g"]) for r in rs]))


def draw(sel, ylog, title, sub, out, call):
    ser = [(i, name, pts) for i, (name, pts) in enumerate(series) if name in sel]
    ys = [y for _, _, pts in ser for _, y in pts]
    if ylog:
        ya = (10 ** math.floor(math.log10(min(min(ys), 0.5))), 10 ** math.ceil(math.log10(max(ys) * 2)), "log")
        yf = pow10
    else:
        ya, yf = (0.85, 1.35), (lambda v: f"{v:.2f}")
    svg = Svg(720)
    svg.text(16, 24, title, size=14, fill=INK, weight="bold")
    svg.text(16, 42, sub, size=11)
    x0, y0, w, h = 96, 70, 560, 300
    xm, ym = axes(svg, x0, y0, w, h, (2000, 12000, "log"), ya, "resolution 1/dx (grid points per unit of x)",
                  "g / g at dx 4e-4", xfmt=lambda v: f"{v:g}", yfmt=yf)
    svg.add(f'<rect x="{x0}" y="{ym(1.1):.1f}" width="{w}" height="{ym(0.9) - ym(1.1):.1f}" fill="{SERIES[2]}" '
            f'fill-opacity="0.18"/>')
    svg.text(x0 + 8, ym(1.1) - 6, "gate band: within 10% of dx 4e-4", size=10)
    for i, name, pts in ser:
        path = " ".join(f"{'M' if j == 0 else 'L'}{xm(px):.1f} {ym(py):.1f}" for j, (px, py) in enumerate(pts))
        svg.add(f'<path d="{path}" fill="none" stroke="{SERIES[i]}" stroke-width="2"/>')
        for px, py in pts:
            marker(svg, SHAPES[i], xm(px), ym(py), SERIES[i], f"{name}: 1/dx {px:g}, ratio {py:.6g}")
    name, (dxc, dy) = call
    pts = dict(series)[name]
    px, py = pts[-1]
    callout(svg, xm(px), ym(py), f"{name} at dx {1 / px:g}: ×{py:.4g}", dx=dxc, dy=dy)
    items = [(name, SERIES[i]) for i, name, _ in ser]
    legend(svg, x0 + w, y0 + h + 58, items[:3])
    legend(svg, x0 + w, y0 + h + 76, items[3:])
    hgt = footnote(svg, [f"choptuik-large-d-raw {commit[:8]} I1156-macm3/stage1b/runs/*.json"],
                   "computed on macbook-air-m3 (Apple M3), l = 0, A = 1e-10, t = 7, eps 0.5, CFL 0.3", [],
                   y0 + h + 88)
    open(out, "w").write(svg.finish(hgt))
    print("wrote", out)


os.makedirs(outdir, exist_ok=True)
names = [n for n, _ in series]
draw(names, True, "Near-vacuum guard against resolution: float64 grows by 8 decades, double-double stays near 1",
     "the same linear code (ell_vac_dd.py) in both arithmetics; g = max |dχ(0)/dt| / A over its value at dx 4e-4",
     os.path.join(outdir, "refine_1b.svg"), ("float64, D 30.07", (-40, 30)))
draw([n for n in names if n.startswith("double")], False,
     "Double-double alone: D 30.07 stays in the gate's band, D 40.02 leaves it by truncation",
     "g over its dx 4e-4 value; the steps between resolutions shrink about 4x per halving of dx (second order)",
     os.path.join(outdir, "refine_1b_dd.svg"), ("double-double, D 40.02", (-60, -30)))
