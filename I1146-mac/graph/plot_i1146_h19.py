#!/usr/bin/env python3
"""i1146_h19.svg: D 50000's h19 against its pre-registration, and the falls |s_N|/|s_(N-2)| against D (#1146).

Top panel: |Delta shift| of each M 48 harmonic release at the far points D 10000, 20000 and 50000, h13 to h19. D 50000's h19
carries the pre-registered band of its shift (comment 7370528493; rings joined by a line) and two limits of stop rule (b): the
registered one (rho_pre of the registration times |s_17|) and the one on the live fit (rho_pre of stop_rule.py on the data of
2026-12-03 times |s_17|).
Bottom panel: the falls h15 to h17 and h17 to h19 at each D, with the two rho_pre values rule (b) compares a fall to.
Standard library only; the primitives are data_graphs.py, vendored in choptuik-large-d hp/ (pass that directory).

    python3 plot_i1146_h19.py far_shifts.csv far_shifts_D50000_0303.csv h19_prediction.out stop_rule_D50000.log \
        <path to choptuik-large-d/hp> out.svg <raw commit>
"""
import csv
import math
import re
import sys

CSV, CSV50, PRED, RULE, HP, OUT, RAW_REV = sys.argv[1:8]
sys.path.insert(0, HP)
from data_graphs import (GRID, INK, INK_SOFT, SERIES, SURFACE, Svg, axes, better_hint, callout, caption, footnote,  # noqa: E402
                         legend, marker)

REPO = "https://github.com/nmoinvaz/choptuik-large-d"
WIDTH, X, W = 900, 96, 690
HA, HB = 300, 250
BAND = (1.23e-30, 2.72e-29)  # comment 7370528493, h19's |shift| (sizes)

rows = {}
for path, Ds in ((CSV, ("10000", "20000")), (CSV50, ("50000",))):
    for r in csv.DictReader(open(path)):
        if r["M"] == "48" and r["D"] in Ds and r["outcome"] in ("released", "floor"):
            rows[(int(r["D"]), int(r["harm"]))] = float(r["shift"])
pred, rule = open(PRED).read(), open(RULE).read()
lim_reg = float(re.search(r"rule \(b\) limit at h19 = rho_pre \|s_17\| = ([0-9.e+-]+)", pred).group(1))
rho_reg = float(re.search(r"rho_pre ([0-9.e+-]+); rule", pred).group(1))
m = re.search(r"h19: s_N .*?rho_pre ([0-9.e+-]+); tail", rule)
rho_live = float(m.group(1))
s17 = abs(rows[(50000, 17)])
lim_live = rho_live * s17
meas = abs(rows[(50000, 19)])
Ds = (10000, 20000, 50000)
BAR10, DDELTA = 2.1e-26, 1e-25  # --bar 2.1e-25 over 10, and --ddelta, of run_stop_rule.sh
fall = lambda D, n: abs(rows[(D, n)]) / abs(rows[(D, n - 2)])

idx = lambda n: (n - 13) // 2
lg = lambda v: math.log10(abs(v))
svg = Svg(WIDTH)
svg.text(16, 28, f"D 50000's h19 is {math.log10(meas / BAND[1]):.1f} decades above its registered band, and its fall from h17 breaks rule (b)",
         size=15, fill=INK, weight="bold")

# panel A
y = caption(svg, X, 58, "|Delta shift| of each M 48 harmonic release",
            "taken + pending − carried per release; D 50000's h19 released at outer 0 with no step. Rings beside h19: registered band.")
xm, ym = axes(svg, X, y, W, HA, (-0.5, 5.5), (-33, -16), "harmonic of the release", "|Delta shift| (log10 scale)",
              xfmt=lambda v: "", yfmt=lambda v: f"1e{int(round(v))}")
better_hint(svg, X, y, W, HA, "right", label="smaller", reverse=True)
for i in range(4):
    svg.line(xm(i), y, xm(i), y + HA, GRID)
    svg.text(xm(i), y + HA + 15, f"h{13 + 2 * i}", size=11, anchor="middle", tabular=True)
names = (("D 10000", 10000, SERIES[0], "circle"), ("D 20000", 20000, SERIES[1], "square"),
         ("D 50000", 50000, SERIES[2], "diamond"))
print(f"{'D':>6} {'stage':>6} {'|shift|':>11}")
for name, D, color, shape in names:
    pts = sorted((n, v) for (d, n), v in rows.items() if d == D and v != 0 and n <= 19)
    svg.add(f'<polyline points="{" ".join(f"{xm(idx(n)):.1f},{ym(lg(v)):.1f}" for n, v in pts)}" fill="none" '
            f'stroke="{color}" stroke-width="2"/>')
    for n, v in pts:
        marker(svg, shape, xm(idx(n)), ym(lg(v)), color, f"{name}, h{n}: {v:+.3e}")
        print(f"{D:>6} {'h' + str(n):>6} {abs(v):11.3e}")
bx = xm(idx(19))
bb = bx + 18  # the registered band and the limits sit beside h19 so they do not cover D 20000's point
svg.line(bb, ym(lg(BAND[0])), bb, ym(lg(BAND[1])), SERIES[2], 2)
for v in BAND:
    svg.add(f'<circle cx="{bb:.1f}" cy="{ym(lg(v)):.1f}" r="5.5" fill="{SURFACE}" stroke="{SERIES[2]}" stroke-width="2.5"/>')
    svg.add(f'<title>D 50000 h19, pre-registered shift band end {v:.3e}</title>')
marker(svg, "diamond", bx, ym(lg(meas)), SERIES[2], f"D 50000, h19: {rows[(50000, 19)]:+.4e}")
for v, label, dy in ((lim_reg, f"rule (b) limit, registered: {lim_reg:.2e}", -8), (lim_live, f"rule (b) limit, live fit: {lim_live:.2e}", -6)):
    ly = ym(lg(v))
    svg.add(f'<line x1="{bb - 12:.1f}" y1="{ly:.1f}" x2="{bb + 40:.1f}" y2="{ly:.1f}" stroke="{INK}" stroke-width="1.5" stroke-dasharray="4 3"/>')
    svg.add(f'<title>stop rule (b) limit at h19, {label.split(": ")[0]}: {v:.4e}</title>')
    svg.text(bb + 46, ly + 4, label, size=11, fill=INK)
svg.text(bb + 46, ym(lg(BAND[0])) + 14, f"registered band {BAND[0]:.2e} to {BAND[1]:.2e}", size=11, fill=INK)
callout(svg, bx, ym(lg(meas)), f"D 50000 h19, released: {meas:.2e}", dx=70, dy=-34)
print(f"h19 at D 50000: band {BAND[0]:.2e} to {BAND[1]:.2e}; limit registered {lim_reg:.4e} (rho_pre {rho_reg:.4e}), live {lim_live:.4e} "
      f"(rho_pre {rho_live:.4e}); measured {meas:.4e}: {meas / BAND[1]:.3g}x the band's top, {meas / lim_reg:.4g}x the registered "
      f"limit, {meas / lim_live:.3g}x the live limit")
rho_last = abs(rows[(50000, 19)]) / abs(rows[(50000, 17)])
t_last = meas * rho_last / (1 - rho_last)
mm = re.search(r"h19: .*?rho choices own ([0-9.e+-]+), .*?tail ([0-9.e+-]+) to ([0-9.e+-]+);", rule)
print(f"if the last fall {rho_last:.4f} repeated at every later stage, the tail from h21 on would sum to {t_last:.3e}: "
      f"{t_last / BAR10:.1f}x bar/10 ({BAR10:.1e}), {t_last / DDELTA:.2f}x ddelta ({DDELTA:.0e}); stop_rule.py's tail upper end "
      f"{float(mm.group(3)):.3e} uses the fitted own ratio {float(mm.group(1)):.4f}")
legend(svg, WIDTH - 16, 96, [(n, c) for n, _, c, _ in names])

# panel B
y2 = caption(svg, X, y + HA + 62, "fall |s_N| / |s_(N-2)| of the release shift against D",
             "rule (b) passes a stage whose fall is at most rho_pre; the registration and stop_rule.py define rho_pre differently (dashed lines).")
xb, yb = axes(svg, X, y2, W, HB, (7000, 70000, "log"), (1e-5, 2, "log"), "far point D", "fall of the shift (log10 scale)",
              xfmt=lambda v: f"{v:g}",
              yfmt=lambda v: f"{v:g}" if abs(math.log10(v) - round(math.log10(v))) < 1e-9 else "")
better_hint(svg, X, y2, W, HB, "right", label="smaller", reverse=True)
falls = (("h15 to h17", 17, SERIES[0], "circle"), ("h17 to h19", 19, SERIES[1], "square"))
print(f"\n{'D':>6} {'fall':>11} {'value':>11}")
for name, n, color, shape in falls:
    pts = [(D, fall(D, n)) for D in Ds]
    svg.add(f'<polyline points="{" ".join(f"{xb(D):.1f},{yb(v):.1f}" for D, v in pts)}" fill="none" stroke="{color}" stroke-width="2"/>')
    for D, v in pts:
        marker(svg, shape, xb(D), yb(v), color, f"D {D}, {name}: {v:.4e}")
        print(f"{D:>6} {name:>11} {v:11.4e}")
for v, label in ((rho_reg, f"rho_pre of the registration, largest h17 to h19 fall at D 10000 and D 20000: {rho_reg:.2e}"), (rho_live, f"rho_pre of stop_rule.py, largest fitted ratio without s_19: {rho_live:.2e}")):
    py = yb(v)
    svg.add(f'<line x1="{X}" y1="{py:.1f}" x2="{X + W}" y2="{py:.1f}" stroke="{INK}" stroke-width="1.5" stroke-dasharray="4 3"/>')
    svg.add(f'<title>{label}</title>')
    svg.text(X + 8, py - 5, label, size=11, fill=INK)
callout(svg, xb(50000), yb(fall(50000, 19)), f"h17 to h19 at D 50000: {fall(50000, 19):.3f}", dx=-170, dy=2)
legend(svg, WIDTH - 16, y2 - 12, [(n, c) for n, _, c, _ in falls])

height = footnote(svg, [f"far_shifts.csv (D 10000, D 20000), far_shifts_D50000_0303.csv (D 50000, live logs read 2026-12-03 14:07 UTC), "
                        f"release_shifts.py, stop_rule.py, raw I1146-mac {RAW_REV}"],
                  "runs: mm5 (D 20000, D 50000) and dh170 (D 10000); graph drawn on the Mac",
                  ["the signs of h19 to h23 differ at D 10000 and D 20000: magnitudes shown"],
                  y2 + HB + 46, repo_url=REPO)
open(OUT, "w").write(svg.finish(height))
