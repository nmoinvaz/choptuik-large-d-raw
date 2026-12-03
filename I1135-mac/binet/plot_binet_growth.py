#!/usr/bin/env python3
"""|p_j| pi^j/(j - 1)! against j for the five beta of check_binet_mp.py (its pcoef, DLMF 5.11.8 at 50 digits).
A level curve means |p_j| ~ C (j - 1)!/pi^j, Borel radius pi; its height is C. Prints the table.
    python3 plot_binet_growth.py <data_graphs dir> [-o binet_growth.svg]
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, sys.argv[1])
sys.path.insert(0, HERE)
import mpmath as mp  # noqa: E402
from check_binet_mp import BETAS, pcoef  # noqa: E402
from data_graphs import SERIES, Svg, axes, callout, caption, footnote, host_specs, marker  # noqa: E402

REPO = "https://github.com/nmoinvaz/choptuik-large-d"


def main():
    out = sys.argv[sys.argv.index("-o") + 1] if "-o" in sys.argv else os.path.join(HERE, "binet_growth.svg")
    mp.mp.dps = 50
    J = 61
    rows = {}
    for beta in BETAS:
        p = pcoef(beta, J)
        rows[beta] = [float(abs(p[j]) * mp.pi ** j / mp.factorial(j - 1)) for j in range(1, J)]
    W, X, Y, PW, PH = 900, 80, 70, 560, 300
    names = ["β = i", "β = 0.3 + 0.7i", "β = −1.2 + 2i", "β = 2.5 − 0.4i", "β = 0.05 − 1.5i"]
    svg = Svg(W)
    y0 = caption(svg, 16, 22, "Binet's series of the prefactor grows as (j − 1)!/π^j: Borel radius π",
                 "|p_j| π^j/(j − 1)! from DLMF 5.11.8 at 50 digits; a level curve is radius π, its height the constant C")
    lg = lambda v: math.log10(max(v, 1e-1))  # noqa: E731
    xm, ym = axes(svg, X, y0 + 10, PW, PH, (0, 60), (-1, 6), "order j",
                  "|p_j| π^j / (j − 1)!  (dimensionless)", xfmt=lambda v: f"{v:g}",
                  yfmt=lambda v: f"1e{v:g}")
    for k, beta in enumerate(BETAS):
        col = SERIES[k]
        pts = [f"{xm(j):.1f},{ym(lg(v)):.1f}" for j, v in zip(range(1, J), rows[beta])]
        svg.add(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="1.5"/>')
        v60 = rows[beta][59]
        marker(svg, "circle", xm(60), ym(lg(v60)), col, f"{names[k]}: j 60, {v60:.4g}")
        svg.text(xm(60) + 12, ym(lg(v60)) + 4, f"{names[k]}  (C {v60:.3g})".replace("e+0", "e"), size=11, fill=col)
    top = BETAS[2]
    callout(svg, xm(52), ym(lg(rows[top][51])), "level from j ≈ 30 (radius π) at height C = 5.5e4",
            dx=-40, dy=-26)
    srcs = ["p_j: check_binet_mp.py pcoef (I1135-mac/binet; mpmath 1.3.0)",
            "Lean: lean/DSS/Proposition4Binet.lean bcoef_bound at 820c447c"]
    height = footnote(svg, srcs, host_specs(), [], y0 + 10 + PH + 50, REPO)
    open(out, "w").write(svg.finish(height))
    print("wrote", out)
    print("| β | j = 15 | j = 30 | j = 45 | j = 60 |")
    print("|---|---|---|---|---|")
    for beta in BETAS:
        r = rows[beta]
        print(f"| {mp.nstr(beta, 3)} | {r[14]:.4g} | {r[29]:.4g} | {r[44]:.4g} | {r[59]:.4g} |")


if __name__ == "__main__":
    main()
