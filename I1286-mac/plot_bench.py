#!/usr/bin/env python3
"""The #1286 benchmark as a graph (README.md): Newton calls (one Jacobian build each) and seconds on the leg for each
mode, the seconds the mean of the two runs, each mode's change against plain Newton of the same session.

    python3 plot_bench.py --graphs HP_DIR --pr DIR --head DIR [--out bench_1286.svg]

HP_DIR holds data_graphs.py (choptuik-large-d's hp). --pr is a folder of bench.sh's runs at the PR's first head
(base, fixed, adaptive), --head one of bench_x.sh's at its later head (base, fixedT, adaptiveT). Prints the table it
draws."""
import argparse
import json
import os
import sys
from fractions import Fraction


def records(d, mode):
    """the solve records of the mode's runs in d, one list per run"""
    out = []
    for rep in (1, 2):
        p = os.path.join(d, f"{mode}_r{rep}_points.jsonl")
        if os.path.exists(p):
            out.append([json.loads(ln) for ln in open(p) if ln.strip()])
    return out


def runs(d, mode):
    """[(seconds, Newton calls)] of the mode's runs in d"""
    return [(sum(r["seconds"] for r in rs), sum(len(r.get("t_its", [])) for r in rs)) for rs in records(d, mode)]


def values(rs):
    """{(D, M): Delta} of a run's last solve at each (D, M), the exact sum of its two parts"""
    return {(r["D"], r["M"]): Fraction(r["Delta"]) + Fraction(r["Delta_lo"]) for r in rs}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--graphs", required=True)
    ap.add_argument("--pr", required=True)
    ap.add_argument("--head", required=True)
    ap.add_argument("--machine", required=True, help="the runs' machine, threads and kernel, for the footnote")
    ap.add_argument("--out", default="bench_1286.svg")
    a = ap.parse_args()
    sys.path.insert(0, a.graphs)
    import data_graphs as g

    # rows top to bottom by session, each session's plain Newton last in the neutral slot
    rows = [("adaptive, 48c3cc0e", a.head, "adaptiveT", g.SERIES[0]),
            ("chord from 1e-8, 48c3cc0e", a.head, "fixedT", g.SERIES[1]),
            ("plain Newton, same session", a.head, "base", g.SERIES[-1]),
            ("adaptive, 67d3662e", a.pr, "adaptive", g.SERIES[2]),
            ("chord from 1e-8, 67d3662e", a.pr, "fixed", g.SERIES[3]),
            ("plain Newton, same session", a.pr, "base", g.SERIES[-1])]
    data, worst = [], Fraction(0)
    for label, d, mode, color in rows:
        rs, base = runs(d, mode), runs(d, "base")
        if not rs or not base:
            sys.exit(f"plot_bench: no runs of {mode} or base in {d}")
        if len({c for _, c in rs}) != 1:
            sys.exit(f"plot_bench: the runs of {mode} in {d} differ in Newton calls: {rs}")
        ref = values(records(d, "base")[0])
        for run in records(d, mode):
            v = values(run)
            if v.keys() != ref.keys():
                sys.exit(f"plot_bench: a run of {mode} in {d} solved other (D, M) than base: {sorted(v)}")
            worst = max([worst] + [abs(v[k] - ref[k]) / abs(ref[k]) for k in ref])
        sec = sum(s for s, _ in rs) / len(rs)
        bsec = sum(s for s, _ in base) / len(base)
        data.append(dict(label=label, color=color, sec=sec, calls=rs[0][1], bsec=bsec, bcalls=base[0][1],
                         reps=[s for s, _ in rs], base=mode == "base"))
    print(f"largest relative Delta difference from plain Newton: {float(worst):.2e}")
    print(f"{'mode':28} {'Newton calls':>12} {'change':>8} {'seconds':>9} {'runs':>17} {'change':>8}")
    for r in data:
        print(f"{r['label']:28} {r['calls']:12d} {g.pct(r['calls'], r['bcalls']):>8} {r['sec']:9.1f} "
              f"{' / '.join(f'{s:.1f}' for s in r['reps']):>17} {g.pct(r['sec'], r['bsec']):>8}")

    W, X, PW = 820, 222, 440
    svg = g.Svg(W)
    y = g.caption(svg, 16, 22, "#1286: chord steps after a Newton step, on a low-D leg of lowD_highM.py",
                  f"D 3.60 to 3.50 at M 80, 96 and 128 (10 solves); every run's Delta at each (D, M) within "
                  f"{float(worst):.1e} relative of plain Newton's in the same session")
    row_h, bar_h = 26, 16

    def panel(top, key, base_key, xmax, xlabel, title, sub, hint):
        yy = g.caption(svg, 16, top, title, sub)
        h = row_h * len(data)
        # blank tick labels as wide as the row labels keep the axis title clear of them
        pad = " " * max(len(r["label"]) for r in data)
        xm, _ = g.axes(svg, X, yy, PW, h, (0, xmax), (0, len(data)), xlabel, "mode", yfmt=lambda v: pad)
        for i, r in enumerate(data):
            cy = yy + row_h * i + row_h / 2
            svg.text(X - 8, cy + 4, r["label"], size=11, fill=g.INK, anchor="end")
            w = xm(r[key]) - X
            svg.add(f'<path d="{g.bar_path(X, cy - bar_h / 2, w, bar_h)}" fill="{r["color"]}">'
                    f'<title>{r["label"]}: {r[key]:.1f}</title></path>')
            change = "" if r["base"] else f"  {g.pct(r[key], r[base_key])}"
            val = f"{r[key]:.0f}" if key == "calls" else f"{r[key]:.0f} s"
            svg.text(X + w + 14, cy + 4, val + change, size=11, fill=g.INK, tabular=True)
        i = min(range(len(data)), key=lambda i: data[i][key])
        g.callout(svg, xm(data[i][key]), yy + row_h * i + row_h / 2, "fewest" if key == "calls" else "fastest",
                  dx=-36, dy=-row_h / 2 - 4)
        g.better_hint(svg, X, yy, PW, h, where="axis", label=hint, reverse=True)
        return yy + h + 44

    xmax_c = 5 * (int(max(r["calls"] for r in data) / 5) + 1)
    y = panel(y + 4, "calls", "bcalls", xmax_c, "Newton calls on the leg (lower is better)",
              "Newton calls, one Jacobian build each", "counted from the solve records", "fewer")
    xmax_s = 50 * (int(max(r["sec"] for r in data) / 50) + 1)
    y = panel(y + 8, "sec", "bsec", xmax_s, "seconds on the leg, mean of two runs (lower is better)",
              "Seconds on x86", "each change against plain Newton run in the same session", "faster")
    height = g.footnote(svg, ["hp, PR #1286 at 67d3662e and 48c3cc0e"],
                        a.machine, [], y - 10, repo_url="https://github.com/nmoinvaz/choptuik-large-d/pull/1286")
    open(a.out, "w").write(svg.finish(height))
    print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
