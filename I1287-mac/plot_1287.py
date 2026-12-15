#!/usr/bin/env python3
"""The #1287 measurements as a graph (README.md): the seconds to build hp's odd derivative matrix entry by entry and by
diagonal, and the time of the f64 dual-lane product by diagonals (multidouble PR #298's example dmat_diagonals) against
the dense one, per M, machine and thread count.

    python3 plot_1287.py --graphs HP_DIR --build build_times.txt --machine LABEL DIR [--machine LABEL DIR] [--out F]

HP_DIR holds data_graphs.py (choptuik-large-d's hp). build_times.txt is odd_dmat_check.py's output; each DIR holds
threads_1.txt, threads_4.txt and threads_8.txt, the example's output at THREADS 1, 4 and 8. Prints the table it draws."""
import argparse
import os
import re
import sys


def products(d):
    """{(threads, M): (dense us, diagonals us)} of the example's outputs in d"""
    out = {}
    for t in (1, 4, 8):
        for ln in open(os.path.join(d, f"threads_{t}.txt")):
            m = re.match(r"M=(\d+) threads=(\d+) dense ([\d.]+) us diagonals ([\d.]+) us", ln)
            if m:
                out[(int(m[2]), int(m[1]))] = (float(m[3]), float(m[4]))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--graphs", required=True)
    ap.add_argument("--build", required=True)
    ap.add_argument("--machine", nargs=2, action="append", metavar=("LABEL", "DIR"), required=True)
    ap.add_argument("--warn", action="append", help="a warning for the footnote, e.g. a noisy machine")
    ap.add_argument("--out", default="bench_1287.svg")
    a = ap.parse_args()
    sys.path.insert(0, a.graphs)
    import data_graphs as g

    build = {}
    for ln in open(a.build):
        m = re.match(r"M=(\d+) dps=\d+ dense ([\d.]+)s diagonals ([\d.]+)s bits match", ln)
        if m and int(m[1]) >= 48:
            build[int(m[1])] = (float(m[2]), float(m[3]))
    machines = [(label, products(d)) for label, d in a.machine]
    Ms = sorted(build)
    if any(sorted({M for _, M in p}) != Ms for _, p in machines):
        sys.exit("plot_1287: the machines' M differ from the build times'")

    print(f"{'M':>4} {'build dense s':>14} {'by diagonal s':>14} {'change':>8}")
    for M in Ms:
        print(f"{M:4d} {build[M][0]:14.5f} {build[M][1]:14.5f} {g.pct(build[M][1], build[M][0]):>8}")
    print(f"\n{'machine':24} {'threads':>7} " + " ".join(f"{'M ' + str(M):>17}" for M in Ms))
    for label, p in machines:
        for t in (1, 4, 8):
            print(f"{label:24} {t:7d} " + " ".join(
                f"{p[(t, M)][0]:6.2f}/{p[(t, M)][1]:6.2f} {g.pct(p[(t, M)][1], p[(t, M)][0]):>5}" for M in Ms))

    W, X, PW = 820, 110, 560
    svg = g.Svg(W)
    y = g.caption(svg, 16, 22, "#1287: hp's odd derivative matrix D by its diagonals",
                  "D[i][j] depends on i - j alone, so 2M - 1 values define it")
    slot = {M: i for i, M in enumerate(Ms)}
    xs = lambda xm, M: xm(slot[M])  # noqa: E731

    # panel 1: building D
    yy = g.caption(svg, 16, y, "Building D in mpmath (40 digits), seconds",
                   "entry by entry (M^2 evaluations) against once per diagonal (2M - 1), on the M5; the same bits")
    h = 150
    lo = min(v for b in build.values() for v in b) / 2
    hi = max(v for b in build.values() for v in b) * 2
    xm, ym = g.axes(svg, X, yy, PW, h, (-0.5, len(Ms) - 0.5), (lo, hi, "log"), "M (tau points)",
                    "seconds (lower is better)", xfmt=lambda v: str(Ms[int(v)]) if v == int(v) and 0 <= v < len(Ms) else "",
                    yfmt=lambda v: f"{v:g}")
    for k, (name, color) in enumerate((("entry by entry", g.SERIES[-1]), ("by diagonal", g.SERIES[0]))):
        pts = [(xs(xm, M), ym(build[M][k])) for M in Ms]
        svg.add('<polyline points="' + " ".join(f"{px:.1f},{py:.1f}" for px, py in pts)
                + f'" fill="none" stroke="{color}" stroke-width="2"/>')
        for M, (px, py) in zip(Ms, pts):
            g.marker(svg, "circle", px, py, color, f"{name}, M {M}: {build[M][k]:.5f} s")
    M = Ms[-1]
    g.callout(svg, xs(xm, M), ym(build[M][1]), g.pct(build[M][1], build[M][0]) + f" at M {M}", dx=-60, dy=-26)
    g.legend(svg, X + PW, yy - 8, [("entry by entry", g.SERIES[-1]), ("by diagonal", g.SERIES[0])])
    g.better_hint(svg, X, yy, PW, h, where="right", label="faster", reverse=True)
    y = yy + h + 52

    # panel 2: the product
    yy = g.caption(svg, 16, y, "The f64 dual-lane product by diagonals, against the dense one",
                   "time change per batch of Fun<4> products, median of 11 rounds; above 0 the diagonal form is slower")
    h = 200
    vals = [float(g.pct(p[(t, M)][1], p[(t, M)][0]).rstrip("%")) for _, p in machines for t in (1, 4, 8) for M in Ms]
    top = 10 * (int(max(vals) / 10) + 2)
    bot = -10 * (int(-min(vals) / 10) + 1) if min(vals) < 0 else -10
    xm, ym = g.axes(svg, X, yy, PW, h, (-0.5, len(Ms) - 0.5), (bot, top), "M (tau points)",
                    "time change (%, lower is better)",
                    xfmt=lambda v: str(Ms[int(v)]) if v == int(v) and 0 <= v < len(Ms) else "",
                    yfmt=lambda v: f"{v:+g}%" if v else "0")
    svg.line(X, ym(0), X + PW, ym(0), g.INK_SOFT, 1.5)
    shapes = {1: "circle", 4: "square", 8: "diamond"}
    series, info = {}, {}
    for mi, (label, p) in enumerate(machines):
        for t in (1, 4, 8):
            k = len(series)
            series[k] = {M: (xs(xm, M), ym(float(g.pct(p[(t, M)][1], p[(t, M)][0]).rstrip("%")))) for M in Ms}
            info[k] = (label, t, g.SERIES[mi], p)
    placed = g.dodge_markers(series, step=7.0, tol=6.0)
    for k, pts in series.items():
        label, t, color, p = info[k]
        svg.add('<polyline points="' + " ".join(f"{series[k][M][0]:.1f},{series[k][M][1]:.1f}" for M in Ms)
                + f'" fill="none" stroke="{color}" stroke-width="1.5" stroke-opacity="0.6"/>')
        for M in Ms:
            px, py = placed[k][M]
            d, c = p[(t, M)]
            g.marker(svg, shapes[t], px, py, color,
                     f"{label}, {t} thread{'s' * (t > 1)}, M {M}: dense {d} us, diagonals {c} us, {g.pct(c, d)}")
    # the first machine's best case
    k0 = min((k for k in series if info[k][0] == machines[0][0]), key=lambda k: min(series[k][M][1] for M in Ms) * -1)
    M0 = max(Ms, key=lambda M: series[k0][M][1])
    t0 = info[k0][1]
    g.callout(svg, *placed[k0][M0], f"{machines[0][0].split(' (')[0]}, best: {g.pct(*machines[0][1][(t0, M0)][::-1])}",
              dx=-90, dy=34)
    g.legend(svg, X + PW, yy - 8, [(label, g.SERIES[i]) for i, (label, _) in enumerate(machines)])
    lx = X + 4
    for t in (1, 4, 8):
        g.marker(svg, shapes[t], lx + 6, yy + h + 52, g.INK_SOFT, f"{t} thread{'s' * (t > 1)}")
        svg.text(lx + 16, yy + h + 56, f"{t} thread{'s' * (t > 1)}", size=11, fill=g.INK)
        lx += 90
    g.better_hint(svg, X, yy, PW, h, where="right", label="faster", reverse=True)
    height = g.footnote(svg, ["multidouble #298 at 496edc32, hp #1287"], ", ".join(label for label, _ in machines),
                        a.warn or [], yy + h + 70,
                        repo_url="https://github.com/nmoinvaz/choptuik-large-d/pull/1287")
    open(a.out, "w").write(svg.finish(height))
    print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
