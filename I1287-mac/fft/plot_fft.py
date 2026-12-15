#!/usr/bin/env python3
"""The product of a circulant or skew-circulant D by FFTs (multidouble's DMat::use_fft) against the dense one, as a
graph: the time change and the largest error per M and thread count, from the example dmat_fft's outputs.

    python3 plot_fft.py --graphs HP_DIR --dir DIR --commit C --machine LABEL [--warn W] [--out F]

HP_DIR holds data_graphs.py (choptuik-large-d's hp). DIR holds the example's outputs threads_1.txt, threads_4.txt and
threads_8.txt (--prefix), made at commit C. Prints the table it draws."""
import argparse
import os
import re
import sys

RUNS = (("1", 1), ("4", 4), ("8", 8))


def runs(d, prefix):
    """{run: {M: (dense us, fft us, dense err, fft err)}} of the example's outputs in d"""
    out = {}
    for name, t in RUNS:
        rows = {}
        for ln in open(os.path.join(d, f"{prefix}_{name}.txt")):
            m = re.match(r"M=(\d+) threads=(\d+) dense ([\d.]+) us fft ([\d.]+) us change \S+ "
                         r"err dense ([\d.]+) fft ([\d.]+)", ln)
            if m:
                if int(m[2]) != t:
                    sys.exit(f"plot_fft: {name} holds threads={m[2]}")
                rows[int(m[1])] = tuple(float(m[k]) for k in (3, 4, 5, 6))
        out[name] = rows
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--graphs", required=True)
    ap.add_argument("--dir", required=True)
    ap.add_argument("--prefix", default="threads")
    ap.add_argument("--commit", required=True)
    ap.add_argument("--machine", required=True)
    ap.add_argument("--warn", action="append", help="a warning for the footnote")
    ap.add_argument("--out", default="fft.svg")
    a = ap.parse_args()
    sys.path.insert(0, a.graphs)
    import data_graphs as g

    now = runs(a.dir, a.prefix)
    Ms = sorted(now["1"])
    if any(sorted(r) != Ms for r in now.values()):
        sys.exit("plot_fft: the runs' M differ")
    chg = lambda r, M: float(g.pct(r[M][1], r[M][0]).rstrip("%"))  # noqa: E731

    print(f"{'run':>4} " + " ".join(f"{'M ' + str(M):>22}" for M in Ms))
    for name, _ in RUNS:
        r = now[name]
        print(f"{name:>4} " + " ".join(f"{r[M][0]:7.3f}/{r[M][1]:7.3f} {g.pct(r[M][1], r[M][0]):>6}" for M in Ms))
    print(f"\n{'M':>4} {'err dense':>10} {'err fft':>8}  (largest error in units of 2^-53 S)")
    for M in Ms:
        print(f"{M:4d} {now['1'][M][2]:10.2f} {now['1'][M][3]:8.2f}")

    W, X, PW = 820, 110, 560
    svg = g.Svg(W)
    y = g.caption(svg, 16, 22, "DMat::use_fft: a skew-circulant D's product by FFTs",
                  "D = Psi^-1 F^-1 Lambda F Psi, so M log M operations replace M^2: mixed radix 2, 3, 4, 5 on lane vectors")
    slot = {M: i for i, M in enumerate(Ms)}
    xfmt = lambda v: str(Ms[int(v)]) if v == int(v) and 0 <= v < len(Ms) else ""  # noqa: E731

    # panel 1: time
    yy = g.caption(svg, 16, y, f"Time change against the dense product, {a.machine.split(' (')[0]}",
                   "per batch of Fun<4> products, median of 11 rounds; below 0 the FFT form is faster")
    h = 200
    vals = [chg(r, M) for r in now.values() for M in Ms]
    top = 10 * (int(max(vals) / 10) + 2)
    bot = -10 * (int(-min(vals) / 10) + 2)
    xm, ym = g.axes(svg, X, yy, PW, h, (-0.5, len(Ms) - 0.5), (bot, top), "M (tau points)",
                    "time change (%, lower is better)", xfmt=xfmt, yfmt=lambda v: f"{v:+g}%" if v else "0")
    svg.line(X, ym(0), X + PW, ym(0), g.INK_SOFT, 1.5)
    names = {"1": "1 thread", "4": "4 threads", "8": "8 threads"}
    series = {name: {M: (xm(slot[M]), ym(chg(now[name], M))) for M in Ms} for name, _ in RUNS}
    placed = g.dodge_markers(series, step=7.0, tol=6.0)
    for k, (name, _) in enumerate(RUNS):
        color = g.SERIES[k]
        svg.add('<polyline points="' + " ".join(f"{series[name][M][0]:.1f},{series[name][M][1]:.1f}" for M in Ms)
                + f'" fill="none" stroke="{color}" stroke-width="1.5" stroke-opacity="0.6"/>')
        for M in Ms:
            d, c = now[name][M][:2]
            g.marker(svg, g.SHAPES[k], *placed[name][M], color,
                     f"{names[name]}, M {M}: dense {d} us, fft {c} us, {g.pct(c, d)}")
    worst = max(((name, M) for name, _ in RUNS for M in Ms), key=lambda nm: chg(now[nm[0]], nm[1]))
    g.callout(svg, *placed[worst[0]][worst[1]], f"{g.pct(now[worst[0]][worst[1]][1], now[worst[0]][worst[1]][0])}, "
              f"{names[worst[0]]}, M {worst[1]}: too few points for the FFT", dx=40, dy=10)
    best = min(((name, M) for name, _ in RUNS for M in Ms), key=lambda nm: chg(now[nm[0]], nm[1]))
    g.callout(svg, *placed[best[0]][best[1]], f"{g.pct(now[best[0]][best[1]][1], now[best[0]][best[1]][0])}, "
              f"{names[best[0]]}, M {best[1]}", dx=-30, dy=-120)
    g.legend(svg, X + PW, yy - 8, [(names[name], g.SERIES[k]) for k, (name, _) in enumerate(RUNS)])
    g.better_hint(svg, X, yy, PW, h, where="right", label="faster", reverse=True)
    y = yy + h + 52

    # panel 2: error
    yy = g.caption(svg, 16, y, "Largest error, in units of 2^-53 S",
                   "S = sum of |D[i][j] x_j| over row i, the bound's scale; hp's odd D in double-double, 1 thread")
    h = 150
    errs = [v for M in Ms for v in now["1"][M][2:]]
    xm, ym = g.axes(svg, X, yy, PW, h, (-0.5, len(Ms) - 0.5), (0, 2 * (int(max(errs) / 2) + 1)), "M (tau points)",
                    "error / (2^-53 S) (lower is better)", xfmt=xfmt, yfmt=lambda v: f"{v:g}")
    bw = 22
    for k, (name, color) in enumerate((("dense", g.SERIES[-1]), ("fft", g.SERIES[0]))):
        for M in Ms:
            v = now["1"][M][2 + k]
            px = xm(slot[M]) + (k - 1) * bw + 1
            svg.add(f'<rect x="{px:.1f}" y="{ym(v):.1f}" width="{bw - 2}" height="{ym(0) - ym(v):.1f}" '
                    f'fill="{color}"><title>{name}, M {M}: {v} x 2^-53 S</title></rect>')
            svg.text(px + (bw - 2) / 2, ym(v) - 4, f"{v:.2f}", size=10, fill=g.INK, anchor="middle", tabular=True)
    g.legend(svg, X + PW, yy - 8, [("dense", g.SERIES[-1]), ("fft", g.SERIES[0])])
    g.better_hint(svg, X, yy, PW, h, where="right", label="smaller", reverse=True)

    height = g.footnote(svg, [f"multidouble perf/dmat-fft at {a.commit}, example dmat_fft"],
                        a.machine, a.warn or [], yy + h + 40,
                        repo_url="https://github.com/nmoinvaz/multidouble")
    open(a.out, "w").write(svg.finish(height))
    print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
