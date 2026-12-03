#!/usr/bin/env python3
"""C(k) = k |y_k/M_k - 1| against k, its maximum over the windows [1, 10], ..., [141, 150], for the six points of
check_stepv_mp.py --part=closed (mp/closed_C.csv), and the same with M_k's l = -1 term dropped (--mut=drop,
mp/closed_C_drop.csv) at x = 0.5, s = 0.5i. A level curve is eq:prop4's O(1/k); slope 1 is a term of order 1.
Prints the table.
    python3 plot_stepv_closed.py <data_graphs dir> [-o stepv_closed.svg]
"""
import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, sys.argv[1])
from data_graphs import INK_SOFT, SERIES, Svg, axes, callout, caption, footnote, host_specs, marker  # noqa: E402

REPO = "https://github.com/nmoinvaz/choptuik-large-d"


def envelopes(path):
    rows = {}
    with open(path) as f:
        for r in csv.DictReader(f):
            rows.setdefault((r["x"], r["s"]), {})[int(r["k"])] = float(r["value"])
    return {key: [(w0 + 4.5, max(v[k] for k in range(w0, w0 + 10))) for w0 in range(1, 142, 10)]
            for key, v in rows.items()}


def slope(pts):
    """least-squares slope of log envelope against log k over the windows [51, 60], ..., [141, 150], as the check"""
    xs, ys = [math.log(a) for a, _ in pts[5:]], [math.log(b) for _, b in pts[5:]]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    return sum((a - mx) * (b - my) for a, b in zip(xs, ys)) / sum((a - mx) ** 2 for a in xs)


def cfmt(t):
    z = complex(t.strip("()").replace(" ", ""))
    im = f"{abs(z.imag):g}i"
    if z.real == 0:
        return im if z.imag > 0 else "−" + im
    return f"{z.real:g} {'+' if z.imag > 0 else '−'} {im}".replace("-", "−")


def main():
    out = sys.argv[sys.argv.index("-o") + 1] if "-o" in sys.argv else os.path.join(HERE, "stepv_closed.svg")
    real = envelopes(os.path.join(HERE, "mp", "closed_C.csv"))
    drop = envelopes(os.path.join(HERE, "mp", "closed_C_drop.csv"))
    W, X, Y, PW, PH = 900, 80, 70, 700, 300
    svg = Svg(W)
    y0 = caption(svg, 16, 22, "eq:prop4: k |y_k/M_k − 1| stays bounded; without the ℓ = −1 term it grows like k",
                 "maximum over windows of 10 orders, y_k from the hypergeometric sum at 400 digits, M_k the closed "
                 "form; log-log axes")
    xm, ym = axes(svg, X, y0 + 10, PW, PH, (5, 150, "log"), (0.3, 100, "log"), "order k (window middle)",
                  "max k |y_k/M_k − 1|  (dimensionless)", xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:g}")
    shapes = ["circle", "square", "diamond", "triangle", "cross", "triangle-down"]
    for n, (key, pts) in enumerate(real.items()):
        col = SERIES[n]
        label = f"x = {key[0]}, s = {cfmt(key[1])}"
        line = " ".join(f"{xm(a):.1f},{ym(b):.1f}" for a, b in pts)
        svg.add(f'<polyline points="{line}" fill="none" stroke="{col}" stroke-width="1.5"/>')
        for a, b in pts:
            marker(svg, shapes[n], xm(a), ym(b), col, f"{label}: k {a - 4.5:g}–{a + 4.5:g}, {b:.4g}")
        ly = y0 + 28 + 17 * n
        marker(svg, shapes[n], X + 24, ly - 4, col, label)
        svg.text(X + 36, ly, label, size=11, fill=col)
    key = next(k for k in drop if k[0] == "0.5" and "0.5j" in k[1] and "-" not in k[1])
    pts = drop[key]
    line = " ".join(f"{xm(a):.1f},{ym(b):.1f}" for a, b in pts)
    svg.add(f'<polyline points="{line}" fill="none" stroke="{INK_SOFT}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    callout(svg, xm(pts[-1][0]), ym(pts[-1][1]),
            f"ℓ = −1 dropped (x = 0.5, s = 0.5i): {pts[-1][1]:.1f} at k 141–150, slope {slope(pts):.2f}",
            dx=-20, dy=110)
    srcs = ["C(k): check_stepv_mp.py --part=closed (I1135-mac/stepv, mpmath 1.3.0)",
            "Lean: Proposition4Product.lean eq_prop4 at 48d25065"]
    height = footnote(svg, srcs, host_specs(), [], y0 + 10 + PH + 50, REPO)
    open(out, "w").write(svg.finish(height))
    print("wrote", out)
    print("| x | s | k 1–10 | k 51–60 | k 101–110 | k 141–150 | slope |")
    print("|---|---|---|---|---|---|---|")
    for key, pts in list(real.items()) + [(("drop " + key[0], key[1]), drop[key])]:
        cells = " | ".join(f"{pts[i][1]:.4g}" for i in (0, 5, 10, 14))
        print(f"| {key[0]} | {key[1]} | {cells} | {slope(pts):.4f} |")


if __name__ == "__main__":
    main()
