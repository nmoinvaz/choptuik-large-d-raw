#!/usr/bin/env python3
"""How well the held fits already fix their harmonics outside the fitted range (#314, scoping of the D = infinity anchor).

For each held harmonic k (5, 7, 9, 11, 13) the spread over the degree-6, 8 and 10 fits (hp/data/held_fit_d6.json,
held_fit.json, held_fit_d10.json) of the pair (a_k, b_k) = sqrt(n) v, relative to the degree-8 fit's amplitude:

    spread_k(x) = sqrt(sum over a, b of (max - min over the three fits)^2) / sqrt(a^2 + b^2)     x = 1 / (D - 2)

It is a spread over fit choices, not an error bar. x = 0 is D = infinity, where an anchor from the inner problem would
pin the fit. Writes fit_spread.csv (the curves), fit_spread_table.csv (x = 0, D 100, D 200) and the SVG.

    python3 plot_fit_spread.py REPO [--out-dir .]        REPO: the choptuik-large-d checkout (hp/data, hp/data_graphs.py)
    python3 plot_fit_spread.py REPO --plant=1e-5 --expect=1e-5
        the control: the degree-10 fit's harmonic 5 scaled by 1 + PLANT; the spread of harmonic 5 at D 100, where the real
        spread is 1e-7, must then read EXPECT within 20% (exit 1 when it does not). --plant=0 --expect=1e-5 must exit 1.
"""
import argparse
import csv
import math
import os
import subprocess
import sys

import numpy as np
from numpy.polynomial.chebyshev import Chebyshev

NAMES = ["held_fit_d6.json", "held_fit.json", "held_fit_d10.json"]
KS = [5, 7, 9, 11, 13]
XD = {"D 100": 1 / 98.0, "D 200": 1 / 198.0}
REPO_URL = "https://github.com/nmoinvaz/choptuik-large-d"


def spreads(fits, k, x, plant=0.0):
    """amplitude-relative spread over the fits of harmonic k at x"""
    vals = []
    for i, d in enumerate(fits):
        ab = []
        for c in "ab":
            v = float(Chebyshev(d["coeffs"][f"{k}{c}"], domain=d["domain"])(x))
            if i == 2 and k == 5:
                v *= 1 + plant
            ab.append(v)
        vals.append(ab)
    vals = np.array(vals)
    ref = vals[1]
    return float(np.hypot(*(vals.max(0) - vals.min(0))) / np.hypot(*ref)), float(np.hypot(*ref))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo")
    ap.add_argument("--out-dir", default=os.path.dirname(os.path.abspath(__file__)))
    ap.add_argument("--plant", type=float, default=0.0)
    ap.add_argument("--expect", type=float, default=None)
    a = ap.parse_args()
    sys.path.insert(0, os.path.join(a.repo, "hp"))
    import json
    from data_graphs import GRID, INK_SOFT, SERIES, Svg, axes, better_hint, callout, caption, footnote, host_specs, legend, marker  # noqa: E501

    fits = [json.load(open(os.path.join(a.repo, "hp", "data", n))) for n in NAMES]
    dom = fits[1]["domain"]
    commit = subprocess.check_output(["git", "-C", a.repo, "rev-parse", "--short=8", "HEAD"], text=True).strip()

    xs = [i * 0.03 / 300 for i in range(0, 301)]
    xs[0] = 1e-9                                              # x = 0 on the log-free x axis, nudged off 0 for 1/x
    rows = []
    for k in KS:
        for x in xs:
            s, amp = spreads(fits, k, x, a.plant)
            rows.append((k, x, 1 / x + 2, s, amp))
    with open(os.path.join(a.out_dir, "fit_spread.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["harmonic", "x=1/(D-2)", "D", "rel_spread_over_degree", "amplitude_deg8"])
        for r in rows:
            w.writerow([r[0], f"{r[1]:.6g}", f"{r[2]:.6g}", f"{r[3]:.4e}", f"{r[4]:.4e}"])
    table = {}
    for k in KS:
        table[k] = [spreads(fits, k, 0.0, a.plant)[0]] + [spreads(fits, k, x, a.plant)[0] for x in XD.values()]
    with open(os.path.join(a.out_dir, "fit_spread_table.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["harmonic", "x=0 (D=inf)", "D 100", "D 200"])
        for k in KS:
            w.writerow([k] + [f"{v:.4e}" for v in table[k]])
    print("| harmonic | x = 0 (D = ∞) | D 100 | D 200 |")
    print("|---|---|---|---|")
    for k in KS:
        print(f"| {k} | " + " | ".join(f"{v:.1e}" for v in table[k]) + " |")

    if a.expect is not None:
        got = table[5][1]
        ok = abs(got - a.expect) <= 0.2 * a.expect
        print(f"control: harmonic 5 at D 100 reads {got:.3e}, expected {a.expect:.3e} within 20%: {'pass' if ok else 'FAIL'}")
        sys.exit(0 if ok else 1)

    svg = Svg(940)
    y = caption(svg, 60, 40, "What the held fits leave open outside their data",
                "spread of √n·(a, b) over the degree-6, 8 and 10 fits, relative to the degree-8 amplitude, against x = 1/(D − 2)")
    y += 28
    X, W, H = 100, 740, 380
    ylo, yhi = -12.0, 2.0                       # log10 of the spread, on a linear axis: the library's log ticks are too dense
    sup = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
    tick = lambda v: "10" + str(int(round(v))).translate(sup)
    xm, ym0 = axes(svg, X, y, W, H, (0, 0.03), (ylo, yhi), "x = 1/(D − 2)   (x = 0 is D = ∞; the fitted states are D 38–73)",
                   "spread over degree, relative (lower is better)", xfmt=lambda v: f"{v:g}", yfmt=tick)
    ym = lambda v: ym0(math.log10(v))
    for e in range(-12, 3):                     # a gridline at every decade; labels between the axis's own ticks (10⁻⁴ is
        svg.line(X, ym0(e), X + W, ym0(e), GRID)    # left to the x = 0 ring of harmonic 5)
        if e in (-12, -8, -6, -3, -2, 2):
            svg.text(X - 6, ym0(e) + 4, tick(e), size=11, anchor="end", tabular=True)
    svg.add(f'<rect x="{xm(dom[0]):.1f}" y="{y:.1f}" width="{xm(dom[1]) - xm(dom[0]):.1f}" height="{H:.1f}" fill="{GRID}" opacity="0.7"/>')
    svg.text((xm(dom[0]) + xm(dom[1])) / 2, y + 16, "fitted states, D 38–73", size=10, anchor="middle")
    for lab, x in XD.items():
        svg.add(f'<line x1="{xm(x):.1f}" y1="{y:.1f}" x2="{xm(x):.1f}" y2="{y + H:.1f}" stroke="{INK_SOFT}" '
                f'stroke-width="1" stroke-dasharray="4 3"/>')
        svg.text(xm(x), y + 14, lab, size=10, anchor="middle")
    for i, k in enumerate(KS):
        pts = [(r[1], r[3]) for r in rows if r[0] == k and 10 ** ylo < r[3] < 10 ** yhi]
        d = " ".join(("M" if j == 0 else "L") + f"{xm(px):.1f},{ym(py):.1f}" for j, (px, py) in enumerate(pts))
        svg.add(f'<path d="{d}" fill="none" stroke="{SERIES[i]}" stroke-width="2"/>')
        for lab, x in [("x = 0", 0.0)] + list(XD.items()):
            s = spreads(fits, k, x, a.plant)[0]
            if 10 ** ylo < s < 10 ** yhi:
                marker(svg, "circle", xm(max(x, 1e-9)), ym(s), SERIES[i], f"harmonic {k}, {lab}: relative spread {s:.2e}")
    better_hint(svg, X, y, W, H, where="right", label="tighter", reverse=True)
    callout(svg, xm(0), ym(table[5][0]), f"harmonic 5 at D = ∞: {table[5][0]:.0e}", dx=70, dy=-50)
    callout(svg, xm(XD["D 200"]), ym(table[5][2]), f"harmonic 5 at D 200: {table[5][2]:.0e}", dx=90, dy=60)
    legend(svg, X + W, y - 12, [(f"harmonic {k}", SERIES[i]) for i, k in enumerate(KS)])
    srcs = [f"hp/data/held_fit_d6.json, held_fit.json, held_fit_d10.json at {commit}",
            "plot_fit_spread.py, raw folder I314-dh610"]
    height = footnote(svg, srcs, host_specs(), [], y + H + 50, REPO_URL)
    out = os.path.join(a.out_dir, "fit_spread.svg")
    open(out, "w").write(svg.finish(height))
    print("wrote", out)


if __name__ == "__main__":
    main()
