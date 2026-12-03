#!/usr/bin/env python3
"""#1156 stage 2: rule R's error (against the tabulated Delta) and rule G's error (against the tabulated gamma) per job,
against D, with the bars 0.1 and 0.06, one series per dx and width.

    python3 plot_s2_verdict.py HP_DIR VERDICT_DIR DATA_COMMIT OUT_SVG

Reads VERDICT_DIR/s2_jobs.csv (i1156_s2_verdict.py's per-job table); jobs without a reading are left out.
"""
import csv
import math
import os
import sys

sys.path.insert(0, sys.argv[1])
from data_graphs import INK, SERIES, SHAPES, Svg, axes, callout, dodge_markers, footnote, legend, marker  # noqa: E402

vdir, commit, out = sys.argv[2], sys.argv[3], sys.argv[4]
rows = [r for r in csv.DictReader(open(os.path.join(vdir, "s2_jobs.csv")))]
KINDS = [(4e-4, 1.0), (2e-4, 1.0), (2e-4, 0.5), (1e-4, 1.0)]


def fdx(dx):
    return f"{dx:.0e}".replace("e-0", "e-")


def val(r, k):
    try:
        v = float(r[k])
    except (KeyError, ValueError):
        return None
    return v if math.isfinite(v) else None


svg = Svg(720)
svg.text(16, 24, "Stage 2 in double-double: rule R and rule G against the tabulated Δ and γ, per job", size=14,
         fill=INK, weight="bold")
svg.text(16, 42, "error = reading − table; shaded: the bar (R 0.1, G 0.06); D 4–14 are the controls, D 20–30 the tests",
         size=11)
x0, w, h = 96, 560, 210
panels = [("ruleR_err", "rule R − Δ", 0.1, 94), ("gamma_err", "rule G − γ", 0.06, 94 + h + 70)]
worst = None
for key, ylab, bar, y0 in panels:
    vals = [v for r in rows if (v := val(r, key)) is not None]
    lim = max(0.15, 1.15 * max((abs(v) for v in vals), default=0.15))
    xm, ym = axes(svg, x0, y0, w, h, (0, 32), (-lim, lim), "spacetime dimension D", ylab,
                  xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:+.2f}" if v else "0")
    svg.add(f'<rect x="{x0}" y="{ym(bar):.1f}" width="{w}" height="{ym(-bar) - ym(bar):.1f}" fill="{SERIES[2]}" '
            f'fill-opacity="0.12"/>')
    svg.text(x0 + 8, ym(bar) - 6, f"bar ±{bar:g}", size=10)
    pts, raw = {}, {}
    for i, (dx, wd) in enumerate(KINDS):
        sel = sorted((float(r["D"]), v) for r in rows
                     if float(r["dx"]) == dx and float(r["width"]) == wd and (v := val(r, key)) is not None)
        pts[i] = {D: (xm(D), ym(v)) for D, v in sel}
        raw[i] = dict(sel)
        for D, v in sel:
            if key == "ruleR_err" and float(D) > 15 and (worst is None or abs(v) > abs(worst[2])):
                worst = (D, (dx, wd), v, xm(D), ym(v))
    moved = dodge_markers(pts, step=7.0, tol=4.0)
    for i, (dx, wd) in enumerate(KINDS):
        for D, (px, py) in sorted(moved[i].items()):
            marker(svg, SHAPES[i], px, py, SERIES[i], f"dx {fdx(dx)}, width {wd:g}: D {D:g}, {ylab} {raw[i][D]:+.4f}")
    if key == "ruleR_err" and worst is not None:
        D, (dx, wd), v, px, py = worst
        callout(svg, px, py, f"largest test error: D {D:.2f}, dx {fdx(dx)}, width {wd:g}: {v:+.3f}",
                dx=-40, dy=(-30 if v > 0 else 30))
legend(svg, x0 + w, 94 + 2 * h + 70 + 58, [(f"dx {fdx(dx)}, width {wd:g}", SERIES[i]) for i, (dx, wd) in
                                          enumerate(KINDS)])
hgt = footnote(svg, [f"choptuik-large-d-raw {commit[:8]} I1156-macm3/stage2/verdict/s2_jobs.csv "
                     "(code/i1156_s2_verdict.py)"],
               "computed on macbook-air-m3 (Apple M3), dh170-fedora and dh370-fedora, l = 0, eps 0.5, CFL 0.3",
               [], 94 + 2 * h + 70 + 70)
open(out, "w").write(svg.finish(hgt))
print("wrote", out)
