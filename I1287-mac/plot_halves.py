#!/usr/bin/env python3
"""The product of a mirrored D from its two halves (multidouble's DMat::use_halves) against the dense one, as a graph:
the time change and the largest error per M and thread count, from the example dmat_halves' outputs.

    python3 plot_halves.py --graphs HP_DIR --dir DIR --commit C --machine LABEL [--before DIR2 C2] [--out F]

HP_DIR holds data_graphs.py (choptuik-large-d's hp). DIR holds the example's outputs idle3_threads_1.txt,
idle3_threads_1b.txt, idle3_threads_4.txt and idle3_threads_8.txt (--prefix), made at commit C; --before names
earlier outputs (prefix idle2) whose M 48 times are marked. Prints the table it draws."""
import argparse
import os
import re
import sys

RUNS = (("1", 1), ("1b", 1), ("4", 4), ("8", 8))


def runs(d, prefix):
    """{run: {M: (dense us, halves us, dense err, halves err)}} of the example's outputs in d"""
    out = {}
    for name, t in RUNS:
        rows = {}
        for ln in open(os.path.join(d, f"{prefix}_threads_{name}.txt")):
            m = re.match(r"M=(\d+) threads=(\d+) dense ([\d.]+) us halves ([\d.]+) us change \S+ "
                         r"err dense ([\d.]+) halves ([\d.]+)", ln)
            if m:
                if int(m[2]) != t:
                    sys.exit(f"plot_halves: {name} holds threads={m[2]}")
                rows[int(m[1])] = tuple(float(m[k]) for k in (3, 4, 5, 6))
        out[name] = rows
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--graphs", required=True)
    ap.add_argument("--dir", required=True)
    ap.add_argument("--prefix", default="idle3")
    ap.add_argument("--commit", required=True)
    ap.add_argument("--machine", required=True)
    ap.add_argument("--before", nargs=2, metavar=("DIR", "COMMIT"))
    ap.add_argument("--before_prefix", default="idle2")
    ap.add_argument("--warn", action="append", help="a warning for the footnote")
    ap.add_argument("--out", default="halves.svg")
    a = ap.parse_args()
    sys.path.insert(0, a.graphs)
    import data_graphs as g

    now = runs(a.dir, a.prefix)
    Ms = sorted(now["1"])
    if any(sorted(r) != Ms for r in now.values()):
        sys.exit("plot_halves: the runs' M differ")
    before = runs(a.before[0], a.before_prefix) if a.before else None
    chg = lambda r, M: float(g.pct(r[M][1], r[M][0]).rstrip("%"))  # noqa: E731

    print(f"{'run':>4} " + " ".join(f"{'M ' + str(M):>22}" for M in Ms))
    for name, _ in RUNS:
        r = now[name]
        print(f"{name:>4} " + " ".join(f"{r[M][0]:7.3f}/{r[M][1]:7.3f} {g.pct(r[M][1], r[M][0]):>6}" for M in Ms))
    if before:
        print(f"\nM {Ms[0]} at {a.before[1]}: " + ", ".join(
            f"{name} {g.pct(before[name][Ms[0]][1], before[name][Ms[0]][0])}" for name, _ in RUNS))
    print(f"\n{'M':>4} {'err dense':>10} {'err halves':>11}  (largest error in units of 2^-53 S)")
    for M in Ms:
        print(f"{M:4d} {now['1'][M][2]:10.2f} {now['1'][M][3]:11.2f}")

    W, X, PW = 820, 110, 560
    svg = g.Svg(W)
    y = g.caption(svg, 16, 22, "DMat::use_halves: a mirrored D's product from its two half-order blocks",
                  "D J = s J D (J reverses the rows), so two products of order M/2 replace one of order M")
    slot = {M: i for i, M in enumerate(Ms)}
    xfmt = lambda v: str(Ms[int(v)]) if v == int(v) and 0 <= v < len(Ms) else ""  # noqa: E731

    # panel 1: time
    yy = g.caption(svg, 16, y, f"Time change against the dense product, {a.machine.split(' (')[0]}",
                   "per batch of Fun<4> products, median of 11 rounds; below 0 the split is faster")
    h = 200
    vals = [chg(r, M) for r in now.values() for M in Ms]
    if before:
        vals += [chg(r, Ms[0]) for r in before.values()]
    top = 10 * (int(max(vals) / 10) + 2)
    bot = -10 * (int(-min(vals) / 10) + 2)
    xm, ym = g.axes(svg, X, yy, PW, h, (-0.5, len(Ms) - 0.5), (bot, top), "M (tau points)",
                    "time change (%, lower is better)", xfmt=xfmt, yfmt=lambda v: f"{v:+g}%" if v else "0")
    svg.line(X, ym(0), X + PW, ym(0), g.INK_SOFT, 1.5)
    names = {"1": "1 thread", "1b": "1 thread, repeat", "4": "4 threads", "8": "8 threads"}
    series = {name: {M: (xm(slot[M]), ym(chg(now[name], M))) for M in Ms} for name, _ in RUNS}
    placed = g.dodge_markers(series, step=7.0, tol=6.0)
    for k, (name, _) in enumerate(RUNS):
        color = g.SERIES[k]
        svg.add('<polyline points="' + " ".join(f"{series[name][M][0]:.1f},{series[name][M][1]:.1f}" for M in Ms)
                + f'" fill="none" stroke="{color}" stroke-width="1.5" stroke-opacity="0.6"/>')
        for M in Ms:
            d, c = now[name][M][:2]
            g.marker(svg, g.SHAPES[k], *placed[name][M], color,
                     f"{names[name]}, M {M}: dense {d} us, halves {c} us, {g.pct(c, d)}")
    if before:
        M = Ms[0]
        for k, (name, _) in enumerate(RUNS):
            d, c = before[name][M][:2]
            px = xm(slot[M]) - 22
            svg.add(f'<circle cx="{px:.1f}" cy="{ym(chg(before[name], M)):.1f}" r="4.5" fill="none" '
                    f'stroke="{g.INK_SOFT}" stroke-width="1.5"><title>{names[name]}, M {M} at {a.before[1]}: '
                    f'dense {d} us, halves {c} us, {g.pct(c, d)}</title></circle>')
        worst = max(RUNS, key=lambda r: chg(before[r[0]], M))[0]
        g.callout(svg, xm(slot[M]) - 22, ym(chg(before[worst], M)),
                  f"at {a.before[1]}, before the loop fix: up to {g.pct(before[worst][M][1], before[worst][M][0])}",
                  dx=40, dy=-6)
    best = min(((name, M) for name, _ in RUNS for M in Ms), key=lambda nm: chg(now[nm[0]], nm[1]))
    g.callout(svg, *placed[best[0]][best[1]], f"{g.pct(now[best[0]][best[1]][1], now[best[0]][best[1]][0])}, "
              f"{names[best[0]]}, M {best[1]}", dx=-230, dy=-70)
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
    for k, (name, color) in enumerate((("dense", g.SERIES[-1]), ("halves", g.SERIES[0]))):
        for M in Ms:
            v = now["1"][M][2 + k]
            px = xm(slot[M]) + (k - 1) * bw + 1
            svg.add(f'<rect x="{px:.1f}" y="{ym(v):.1f}" width="{bw - 2}" height="{ym(0) - ym(v):.1f}" '
                    f'fill="{color}"><title>{name}, M {M}: {v} x 2^-53 S</title></rect>')
            svg.text(px + (bw - 2) / 2, ym(v) - 4, f"{v:.2f}", size=10, fill=g.INK, anchor="middle", tabular=True)
    g.legend(svg, X + PW, yy - 8, [("dense", g.SERIES[-1]), ("halves", g.SERIES[0])])
    g.better_hint(svg, X, yy, PW, h, where="right", label="smaller", reverse=True)

    height = g.footnote(svg, [f"multidouble perf/dmat-halves at {a.commit}, example dmat_halves"]
                        + ([f"open circles: {a.before[1]}"] if before else []),
                        a.machine, a.warn or [], yy + h + 40,
                        repo_url="https://github.com/nmoinvaz/multidouble")
    open(a.out, "w").write(svg.finish(height))
    print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
