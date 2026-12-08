#!/usr/bin/env python3
"""#1206: the cut formula against #1220's loop of full solves (loop/score_loop.csv): |direct - K48| for A7 and A8, A8's
|K56 - K48| spread and the solves' err_sum, on a log axis against D. Writes loop/formula_vs_loop.svg and prints the same table.
    graph_loop.py HP_DIR       (HP_DIR holds data_graphs.py)"""
import csv
import os
import sys

sys.path.insert(0, sys.argv[1])
import data_graphs as G  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, "..", "loop", "score_loop.csv"))))
series = [("A7 K48 miss", "A7_miss", G.SERIES[0], "circle"), ("A8 K48 miss", "A8_miss", G.SERIES[1], "square"),
          ("A8 K56 − K48", "A8_spread", G.SERIES[2], "diamond"), ("solve's err_sum", "err_sum", G.SERIES[-1], "triangle")]
svg = G.Svg(860)
x0, y0, w, h = 90, 90, 700, 380
top = G.caption(svg, 16, 24, "Cut formula against 127 full solves, D 74 to 215 (#1220's loop)",
                "Absolute miss of the K 48 fit, A8's K 56 − K 48 spread (the rule's yardstick: |r| ≤ 3) and each solve's own err_sum")
xm, ym = G.axes(svg, x0, y0, w, h, (70, 220), (1e-25, 1e-15, "log"), "dimension D", "absolute value (log scale)",
                xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"1e{round(__import__('math').log10(v))}")
for label, key, color, shape in series:
    for r in rows:
        v = abs(float(r[key]))
        if v > 0:
            G.marker(svg, shape, xm(float(r["D"])), ym(min(max(v, 1e-25), 1e-15)), color, f"D {r['D']}: {label} {v:.3e}")
G.legend(svg, x0 + w, y0 - 14, [(s[0], s[2]) for s in series])
G.better_hint(svg, x0, y0, w, h, where="right", label="smaller", reverse=True)
bad = [r for r in rows if abs(float(r["A8_r"])) > 3]
if bad:
    b = max(bad, key=lambda r: abs(float(r["A8_r"])))
    G.callout(svg, xm(float(b["D"])), ym(abs(float(b["A8_miss"]))), f"A8 |r| > 3 at {len(bad)} D (130–160)")
hgt = G.footnote(svg, ["fits: hp/data A7 allrows, raw I1206-mac/a8", "solves: raw I1220-win2 loop, graded 2026-12-08"], "",
                 [], y0 + h + 50, "https://github.com/nmoinvaz/choptuik-large-d")
open(os.path.join(HERE, "..", "loop", "formula_vs_loop.svg"), "w").write(svg.finish(hgt))
print("| D | A7 miss | A8 miss | A8 K56-K48 | A8 r | err_sum |")
print("|---|---|---|---|---|---|")
for r in rows[::10]:
    print(f"| {r['D']} | {float(r['A7_miss']):.2e} | {float(r['A8_miss']):.2e} | {float(r['A8_spread']):.2e} | {float(r['A8_r']):+.2f} | {float(r['err_sum']):.1e} |")
