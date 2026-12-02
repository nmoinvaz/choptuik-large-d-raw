#!/usr/bin/env python3
"""i542_gap.svg: the two inverse-iteration starts at the phys control never agree (#542, pilot stopped at P1).

Reads the step table of diag/diag_gap_phys.log (D 55.0351, M 48, kf 23, lambda_phys 2.047684127712, exact double-double
matrix): per step, 1 - |cos| between start A's and start B's iterate, and each start's change from its previous iterate.
The gate on the two-start value is 1e-6. Standard library only; the primitives are data_graphs.py, vendored in
choptuik-large-d hp/ (pass that directory). Prints the plotted numbers.

    python3 plot_i542_gap.py <path to diag_gap_phys.log> <path to choptuik-large-d/hp> <out.svg> <raw commit of the log>
"""
import re
import sys

LOG, HP, OUT, RAW_REV = sys.argv[1:5]
sys.path.insert(0, HP)
from data_graphs import GRID, INK, INK_SOFT, SERIES, Svg, axes, better_hint, callout, caption, footnote, legend, marker  # noqa: E402

REPO = "https://github.com/nmoinvaz/choptuik-large-d"
WIDTH, X, W, H = 900, 96, 690, 320
GATE = 1e-6
ROW = re.compile(r"step (\d+): sigma A \S+ B \S+; 1-cos to previous A (\S+) B (\S+); 1-cos A vs B (\S+)")

rows = []
for line in open(LOG):
    m = ROW.search(line)
    if m:
        a = lambda s: None if s == "nan" else float(s)
        rows.append((int(m.group(1)), a(m.group(2)), a(m.group(3)), float(m.group(4))))
assert [r[0] for r in rows] == list(range(1, 15)), "expected the 14 steps of the first section"

svg = Svg(WIDTH)
svg.text(16, 28, "The two starts' inverse iteration never agrees at the phys control", size=15, fill=INK, weight="bold")
y = caption(svg, X, 58, "1 − |cos| against the inverse-iteration step",
            "D 55.0351, M 48, kf 23, λ = 2.047684127712, exact double-double matrix; two random starts, A and B.")
lo, hi = 3e-7, 2e-1
xm, ym = axes(svg, X, y, W, H, (0, 15), (lo, hi, "log"), "inverse-iteration step",
              "1 − |cos| of two iterates (log scale)", xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:.0e}")
better_hint(svg, X, y, W, H, "right", label="better", reverse=True)

# gate: dashed gray line
svg.add(f'<line x1="{X}" y1="{ym(GATE):.1f}" x2="{X + W}" y2="{ym(GATE):.1f}" stroke="{SERIES[-1]}" '
        f'stroke-width="1.6" stroke-dasharray="6 4"/>')
svg.text(X + W - 4, ym(GATE) - 6, "gate 1e-6", size=11, fill=INK_SOFT, anchor="end")

names = (("start A vs start B", 3, SERIES[0]), ("A, change from its previous iterate", 1, SERIES[1]),
         ("B, change from its previous iterate", 2, SERIES[2]))
for name, idx, color in names:
    pts = [(r[0], r[idx]) for r in rows if r[idx] is not None and r[idx] > 0]
    svg.add(f'<polyline points="{" ".join(f"{xm(s):.1f},{ym(v):.1f}" for s, v in pts)}" fill="none" '
            f'stroke="{color}" stroke-width="2"/>')
    for s, v in pts:
        marker(svg, "circle", xm(s), ym(v), color, f"{name}, step {s}: {v:.2g}")
legend(svg, WIDTH - 16, 96, [(n, c) for n, _, c in names])

first, last = rows[0], max(rows, key=lambda r: r[3])
callout(svg, xm(first[0]), ym(first[3]), f"step 1: {first[3]:.1e}", dx=34, dy=-30)
callout(svg, xm(last[0]), ym(last[3]), f"peak {last[3]:.1e} at step {last[0]}, {last[3] / GATE:.0f}x the gate", dx=-40, dy=-44)

print("step  A-vs-B   A-prev   B-prev")
for s, pa, pb, ab in rows:
    print(f"{s:4d}  {ab:.1e}  {'nan' if pa is None else format(pa, '.1e'):>7}  {'nan' if pb is None else format(pb, '.1e'):>7}")
print(f"peak {last[3]:.2e} at step {last[0]}; gate {GATE:g}; ratio {last[3] / GATE:.0f}")

height = footnote(svg, [f"diag/diag_gap_phys.log, diag_gap.py, raw I542-dh170 {RAW_REV}"], "dh170-fedora, Intel i7-7700, 8 threads",
                  ["one pair of random starts; the cause of the gap is a hypothesis, not shown"], y + H + 46, repo_url=REPO)
open(OUT, "w").write(svg.finish(height))
