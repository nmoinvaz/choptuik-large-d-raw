#!/usr/bin/env python3
"""i1146_shifts.svg: the Delta shift of each M 48 harmonic release at the far points D 10000, 20000 and 50000 (#1146).

Per stage n (13, 15, ...): |shift| = |taken + pending - carried|, from far_shifts.csv (release_shifts.py). For D 50000's
h17, which has not released, two quantities of a different kind are shown: the pre-registered outer 0 own shift (comment
7349713087) and the measured one, outer 0's dDelta_full minus h15's untaken pending, from the live release_ls.jsonl.
Standard library only; the primitives are data_graphs.py, vendored in choptuik-large-d hp/ (pass that directory).

    python3 plot_i1146_shifts.py far_shifts.csv release_ls_D50000.jsonl <path to choptuik-large-d/hp> out.svg <raw commit>
"""
import csv
import json
import math
import sys

CSV, LIVE, HP, OUT, RAW_REV = sys.argv[1:6]
sys.path.insert(0, HP)
from data_graphs import (GRID, INK, INK_SOFT, SERIES, SURFACE, Svg, axes, better_hint, callout, caption, footnote,  # noqa: E402
                         legend, marker)

REPO = "https://github.com/nmoinvaz/choptuik-large-d"
WIDTH, X, W, H = 900, 96, 690, 330
PRED_OWN = -3.76e-26  # comment 7349713087, h17's own shift at D 50000

rows = {}
for r in csv.DictReader(open(CSV)):
    if r["M"] == "48" and r["D"] in ("10000", "20000", "50000") and r["outcome"] in ("released", "floor"):
        rows[(int(r["D"]), int(r["harm"]))] = float(r["shift"])

live = [json.loads(l) for l in open(LIVE) if l.strip()]
h15 = [x for x in live if x["harm"] == 15][-1]["dDelta_full"]
h17_0 = [x for x in live if x["harm"] == 17 and x["outer"] == 0][0]["dDelta_full"]
meas_own = h17_0 - h15

idx = lambda n: (n - 13) // 2
lg = lambda v: math.log10(abs(v))
svg = Svg(WIDTH)
svg.text(16, 28, "Delta shift per harmonic release at the far points; D 50000's h17 has not released",
         size=15, fill=INK, weight="bold")
y = caption(svg, X, 58, "|Delta shift| of each M 48 harmonic release",
            "taken + pending − carried per release; D 50000's h17 is outer 0's own shift, not the stage's final shift.")
xm, ym = axes(svg, X, y, W, H, (-0.5, 5.5), (-33, -16), "harmonic of the release", "|Delta shift| (log10 scale)",
              xfmt=lambda v: "",
              yfmt=lambda v: f"1e{int(round(v))}")
better_hint(svg, X, y, W, H, "right", label="smaller", reverse=True)
for i in range(6):  # one tick per stage; the frame's own ticks fall on every second one
    svg.line(xm(i), y, xm(i), y + H, GRID)
    svg.text(xm(i), y + H + 15, f"h{13 + 2 * i}", size=11, anchor="middle", tabular=True)

names = (("D 10000", 10000, SERIES[0], "circle"), ("D 20000", 20000, SERIES[1], "square"),
         ("D 50000", 50000, SERIES[2], "diamond"))
print(f"{'D':>6} {'stage':>6} {'|shift|':>11}")
for name, D, color, shape in names:
    pts = sorted((n, v) for (d, n), v in rows.items() if d == D and v != 0)
    svg.add(f'<polyline points="{" ".join(f"{xm(idx(n)):.1f},{ym(lg(v)):.1f}" for n, v in pts)}" fill="none" '
            f'stroke="{color}" stroke-width="2"/>')
    for n, v in pts:
        marker(svg, shape, xm(idx(n)), ym(lg(v)), color, f"{name}, h{n}: {v:+.3e}")
        print(f"{D:>6} {'h' + str(n):>6} {abs(v):11.3e}")

px, pm = xm(idx(17)), ym(lg(PRED_OWN))
svg.add(f'<circle cx="{px:.1f}" cy="{pm:.1f}" r="5.5" fill="{SURFACE}" stroke="{SERIES[2]}" stroke-width="2.5"/>')
svg.add(f'<title>D 50000 h17 outer 0 own shift, predicted {PRED_OWN:+.3e}</title>')
marker(svg, "triangle", xm(idx(17)), ym(lg(meas_own)), SERIES[2], f"D 50000 h17 outer 0 own shift, measured {meas_own:+.4e}")
print(f"{50000:>6} {'h17 pred':>9} {abs(PRED_OWN):11.3e}\n{50000:>6} {'h17 meas':>9} {abs(meas_own):11.3e}  ratio {meas_own / PRED_OWN:.3f}")
callout(svg, xm(idx(17)), ym(lg(meas_own)),
        f"D 50000 h17, outer 0 only: {abs(meas_own):.2e} (triangle), prediction {abs(PRED_OWN):.2e} (ring)", dx=60, dy=-56)

legend(svg, WIDTH - 16, 96, [(n, c) for n, _, c, _ in names])
height = footnote(svg, [f"far_shifts.csv, release_shifts.py and the live release_ls.jsonl of D 50000, raw I1146-mac {RAW_REV}"],
                  "runs: mm5 (D 20000, D 50000) and dh170 (D 10000); graph drawn on the Mac",
                  ["h17 at D 50000 is outer 0 only; its stage shift is final at release",
                   "h19-h23 at D 10000 and 20000 are 1e-29 to 1e-32 and change sign: magnitudes shown"],
                  y + H + 46, repo_url=REPO)
open(OUT, "w").write(svg.finish(height))
