#!/usr/bin/env python3
"""Graphs of check_b6p_full.py's CSVs (#1135, FORMAL.md row 15): the order of W − I = t^(−𝓣₀)U − I near t = 0, and
the uniformity in n of n sup‖r‖/‖k‖ and n sup‖v‖/(e^(nψ)t‖k‖).
    python3 plot_b6p.py --hp=<choptuik-large-d>/hp [--dir=.]
reads order.csv and uniform.csv from --dir and writes order.svg and uniform.svg there.
"""
import csv
import math
import os
import sys


def opt(name, default):
    for a in sys.argv[1:]:
        if a.startswith("--%s=" % name):
            return a.split("=", 1)[1]
    return default


sys.path.insert(0, opt("hp", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "hp")))
import data_graphs  # noqa: E402
from data_graphs import INK, INK_SOFT, SERIES, Svg, axes, caption, footnote, host_specs, marker, text_width  # noqa: E402

DIR = opt("dir", os.path.dirname(os.path.abspath(__file__)))
REPO = "https://github.com/nmoinvaz/choptuik-large-d"
SRC = "raw I1135-mac/b6p/check_b6p_full.py"


def rows(name):
    with open(os.path.join(DIR, name)) as f:
        return [{k: float(v) for k, v in r.items()} for r in csv.DictReader(f)]


def decades(step):
    """Log ticks at every step-th power of ten only (16 decades of 1, 2, 5 would overlap)."""
    def ticks(lo, hi):
        e0, e1 = math.ceil(math.log10(lo) - 1e-9), math.floor(math.log10(hi) + 1e-9)
        return [10.0 ** e for e in range(e0, e1 + 1) if e % step == 0]
    return ticks


def legend_lr(svg, x, y, items):
    """Each dot directly left of its own label, items as (label, color)."""
    for label, color in items:
        svg.add('<circle cx="%.1f" cy="%.1f" r="4.5" fill="%s"/>' % (x + 4.5, y - 4, color))
        svg.text(x + 14, y, label, size=11, fill=INK)
        x += 14 + text_width(label, 11) + 24


def sci(v):
    e = int(round(math.log10(v)))
    return "1" if e == 0 else "10^%d" % e


def polyline(svg, pts, color, dash=""):
    d = ' stroke-dasharray="%s"' % dash if dash else ""
    svg.add('<polyline points="%s" fill="none" stroke="%s" stroke-width="2"%s/>'
            % (" ".join("%.1f,%.1f" % p for p in pts), color, d))


def order_graph():
    r = rows("order.csv")
    W, X, Y, PW, PH = 780, 90, 0, 600, 320
    svg = Svg(W)
    y0 = caption(svg, 16, 22, "t^(−𝓣₀)U − I near t = 0 is of order t^(1−ρ), not t, when 0 < ρ < 1",
                 "ρ = 0.3: ‖W − I‖/t^0.7 stays flat while ‖W − I‖/t grows as t^(−0.3); at ρ = 0 (control) "
                 "‖W − I‖/t stays bounded")
    keep = data_graphs.nice_log_ticks
    data_graphs.nice_log_ticks = decades(2)
    xm, ym = axes(svg, X, y0 + 10, PW, PH, (1e-20, 1e-4, "log"), (0.1, 1e7, "log"), "t",
                  "‖W − I‖ divided by the power shown", xfmt=sci, yfmt=sci)
    data_graphs.nice_log_ticks = keep
    series = [("ratio_rho", "‖W − I‖/t^0.7 at ρ = 0.3", SERIES[0], ""),
              ("ratio_t", "‖W − I‖/t at ρ = 0.3", SERIES[1], ""),
              ("ratio_t_rho0", "‖W − I‖/t at ρ = 0", SERIES[2], "6 4")]
    for key, _, col, dash in series:
        polyline(svg, [(xm(p["t"]), ym(p[key])) for p in r], col, dash)
    for key, lab, col, _ in series:
        for p in (r[0], r[-1]):
            marker(svg, "circle", xm(p["t"]), ym(p[key]), col, "%s: %.4g at t = %.3g" % (lab, p[key], p["t"]))
    flat = [p["ratio_rho"] for p in r]
    grow = r[0]["ratio_t"] / r[-1]["ratio_t"]
    c0 = [p["ratio_t_rho0"] for p in r]
    svg.text(xm(1e-19), ym(min(flat)) + 18, "max/min %.4f" % (max(flat) / min(flat)), size=11, fill=INK_SOFT)
    svg.text(xm(1e-12), ym(r[len(r) // 2]["ratio_t"]) - 12, "grows by %.4g" % grow, size=11, fill=INK_SOFT)
    svg.text(xm(1e-9), ym(max(c0)) - 12, "max/min %.4f" % (max(c0) / min(c0)), size=11, fill=INK_SOFT)
    legend_lr(svg, X, y0 + 2, [(lab, col) for _, lab, col, _ in series])
    height = footnote(svg, ["data: order.csv from %s --part=order" % SRC], host_specs(), [], y0 + 10 + PH + 50, REPO)
    out = os.path.join(DIR, "order.svg")
    open(out, "w").write(svg.finish(height))
    print("wrote", out)


def uniform_graph():
    r = rows("uniform.csv")
    W, X, PW, PH = 780, 90, 600, 300
    svg = Svg(W)
    y0 = caption(svg, 16, 22, "n sup‖r‖ and n sup‖v‖/(e^(nψ)t) settle to constants: one C for every n",
                 "the bounds ‖r‖ ≤ C‖k‖/n and ‖v‖ ≤ Ce^(nψ)t‖k‖/n of lemmaB6P_full, maxima over t ∈ (0, ½] "
                 "and three k")
    xm, ym = axes(svg, X, y0 + 10, PW, PH, (2.0, 2048.0, "log"), (0.0, 3.5), "n",
                  "n × sup over t and k", xfmt=lambda v: "%g" % v, yfmt=lambda v: "%g" % v)
    series = [("q_r", "n sup‖r‖/‖k‖", SERIES[0], "circle"),
              ("q_v", "n sup‖v‖/(e^(nψ)t‖k‖)", SERIES[1], "square")]
    for key, lab, col, shape in series:
        polyline(svg, [(xm(p["n"]), ym(p[key])) for p in r], col)
        for p in r:
            marker(svg, shape, xm(p["n"]), ym(p[key]), col, "%s at n = %d: %.6g" % (lab, p["n"], p[key]))
        last = r[-1]
        svg.text(xm(last["n"]) + 10, ym(last[key]) + 18, "%.4f" % last[key], size=11, fill=INK_SOFT)
    legend_lr(svg, X, y0 + 2, [(lab, col) for _, lab, col, _ in series])
    height = footnote(svg, ["data: uniform.csv from %s --part=uniform" % SRC], host_specs(), [], y0 + 10 + PH + 50,
                      REPO)
    out = os.path.join(DIR, "uniform.svg")
    open(out, "w").write(svg.finish(height))
    print("wrote", out)


if __name__ == "__main__":
    order_graph()
    uniform_graph()
