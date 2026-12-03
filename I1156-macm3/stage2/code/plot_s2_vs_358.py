#!/usr/bin/env python3
"""#1156 stage 2 against #358: the relative difference of the bisection's A_lo, double-double against float64, per
shared job, against D (log scale; a difference of 0, the same bits, is drawn on the floor).

    python3 plot_s2_vs_358.py HP_DIR S2_VS_358_CSV DATA_COMMIT OUT_SVG
"""
import csv
import math
import sys

sys.path.insert(0, sys.argv[1])
import data_graphs  # noqa: E402
from data_graphs import INK, SERIES, SHAPES, Svg, axes, callout, footnote, legend, marker  # noqa: E402

rows = list(csv.DictReader(open(sys.argv[2])))
commit, out = sys.argv[3], sys.argv[4]
FLOOR = 1e-15
data_graphs.nice_log_ticks = lambda lo, hi: [10.0 ** e for e in range(math.ceil(math.log10(lo) - 1e-9),
                                                                      math.floor(math.log10(hi) + 1e-9) + 1, 2)]
svg = Svg(720)
svg.text(16, 24, "Same jobs, two arithmetics: double-double against #358's float64 drifts apart with D", size=14,
         fill=INK, weight="bold")
svg.text(16, 42, "|A_lo(double-double) − A_lo(float64)| / A_lo(float64) at the bisection's end, width 1; "
         "the floor marks the same bits", size=11)
x0, y0, w, h = 96, 70, 560, 300
xm, ym = axes(svg, x0, y0, w, h, (0, 24), (FLOOR, 1e-4, "log"), "spacetime dimension D",
              "relative difference of A_lo", xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"1e{round(math.log10(v))}")
KINDS = [("0.0004", "dx 4e-4"), ("0.0002", "dx 2e-4")]
for i, (dx, lab) in enumerate(KINDS):
    pts = sorted((float(r["D"]), max(abs(float(r["A_lo_rel_diff"])), FLOOR)) for r in rows
                 if r["dx"] == dx and r["width"] == "1.0")
    path = " ".join(f"{'M' if j == 0 else 'L'}{xm(px):.1f} {ym(py):.1f}" for j, (px, py) in enumerate(pts))
    svg.add(f'<path d="{path}" fill="none" stroke="{SERIES[i]}" stroke-width="2"/>')
    for px, py in pts:
        marker(svg, SHAPES[i], xm(px) + (i - 0.5) * 8, ym(py), SERIES[i],
               f"{lab}: D {px:g}, relative difference {py:.3g}" + (" (same bits)" if py == FLOOR else ""))
svg.text(xm(4) - 14, ym(FLOOR) - 8, "D 4: same bits", size=10, anchor="end")
r20 = next(r for r in rows if r["dx"] == "0.0002" and float(r["D"]) > 20 and r["width"] == "1.0")
callout(svg, xm(float(r20["D"])), ym(abs(float(r20["A_lo_rel_diff"]))),
        f"D 20.04, dx 2e-4: rule R {r20['ruleR_f64']} → {r20['ruleR_dd']}, γ {r20['gamma_f64']} → {r20['gamma_dd']}",
        dx=-30, dy=-28)
legend(svg, x0 + w, y0 + h + 58, [(lab, SERIES[i]) for i, (_, lab) in enumerate(KINDS)])
hgt = footnote(svg, [f"choptuik-large-d-raw {commit[:8]} I1156-macm3/stage2/summary/s2_vs_358.csv "
                     "(code/s2_vs_358.py; float64: I358-macm3/stage2/verdict/s2_jobs.csv)"],
               "double-double on macbook-air-m3 and dh170-fedora, float64 (#358) on macbook-air-m3; l = 0, eps 0.5, "
               "CFL 0.3", [], y0 + h + 70)
open(out, "w").write(svg.finish(hgt))
print("wrote", out)
