"""#1121: residual time against ks, tiled float kernel (A) and 32-bit NTT kernel (N), D 50000 and D 100000 states.

Reads the logs beside it, prints the table and writes time_vs_ks.svg.
    python3 graph_time_vs_ks.py
"""
import math
import os
import re

from data_graphs import (INK, INK_SOFT, SERIES, Svg, axes, callout, better_hint, dodge_markers, footnote, legend,
                         marker, pct)

HERE = os.path.dirname(os.path.abspath(__file__))
LINE = re.compile(r"^ks (\d+): setup [\d.]+ s, residual ([\d.]+) s, .* maxrss (\d+) MB", re.M)

# (series, log); every run is one residual at 4 threads, 8 parts, HP_HORIZON_RELAXED=1
RUNS = [(s, f"{d}/{s}.ks{ks}.log") for s in "AN" for d, ks in
        (("runs", 27918), ("runs_rep", 27918), ("runs", 51000), ("d100k", 100600))]
# #1119's tiled runs on dh610 (I1119-dh610/gate_d50000/d50k_new27918.log, d50k_new51000.log): nice 19, load 12 to 15, forced inlining
H1119 = [(27918, 1305.7), (51000, 4463.7)]

rows = []
for s, f in RUNS:
    m = LINE.search(open(os.path.join(HERE, f)).read())
    rows.append({"s": s, "ks": int(m[1]), "t": float(m[2]), "rss": int(m[3])})
print(f"{'kernel':7} {'ks':>6} {'residual s':>11} {'s/order':>8} {'max RSS MB':>10}")
for r in rows:
    print(f"{r['s']:7} {r['ks']:6d} {r['t']:11.1f} {r['t'] / r['ks']:8.4f} {r['rss']:10d}")
for ks, t in H1119:
    print(f"{'dh610':7} {ks:6d} {t:11.1f} {t / ks:8.4f} {'':>10}")


def last(s, ks):
    return [r["t"] for r in rows if r["s"] == s and r["ks"] == ks][-1]


def ratio(ks):
    a = [r["t"] for r in rows if r["s"] == "A" and r["ks"] == ks]
    n = [r["t"] for r in rows if r["s"] == "N" and r["ks"] == ks]
    return (sum(n) / len(n)) / (sum(a) / len(a))


for ks in (27918, 51000, 100600):
    print(f"ks {ks}: N / A = {ratio(ks):.3f}")

W, X, Y, PW, PH = 760, 96, 96, 560, 300
svg = Svg(W)
svg.text(16, 24, "Residual time against ks: tiled float kernel and 32-bit NTT kernel", size=14, fill=INK, weight="bold")
svg.text(16, 42, "One octo-double residual, 4 threads, 8 parts, D 50000 (ks 27918, 51000) and D 100000 (ks 100600). Both axes log.", size=11)
xmap, ymap = axes(svg, X, Y, PW, PH, (20000, 150000, "log"), (200, 6000, "log"), "orders ks", "residual time (s)",
                  xfmt=lambda v: f"{int(v):,}", yfmt=lambda v: f"{int(v):,}")
better_hint(svg, X, Y, PW, PH, "right", "faster", reverse=True)

COLOR = {"A": SERIES[0], "N": SERIES[1], "H": SERIES[-1]}
SHAPE = {"A": "circle", "N": "square", "H": "diamond"}
NAME = {"A": "tiled (A), dh370", "N": "NTT (N), dh370", "H": "tiled, #1119, dh610"}
pts = {0: {}, 1: {}, 2: {}}
for r in rows:
    pts["AN".index(r["s"])].setdefault((r["ks"], r["t"]), (xmap(r["ks"]), ymap(r["t"])))
for ks, t in H1119:
    pts[2][(ks, t)] = (xmap(ks), ymap(t))
pts = dodge_markers(pts, step=13)
for i, s in enumerate("ANH"):
    line = sorted(pts[i].values())
    mean = {}
    for (ks, t), p in pts[i].items():
        mean.setdefault(ks, []).append(p)
    mid = [(sum(q[0] for q in v) / len(v), sum(q[1] for q in v) / len(v)) for _, v in sorted(mean.items())]
    svg.add('<polyline points="' + " ".join(f"{px:.1f},{py:.1f}" for px, py in mid) +
            f'" fill="none" stroke="{COLOR[s]}" stroke-width="2"' + (' stroke-dasharray="5 3"' if s == "H" else "") + "/>")
for i, s in enumerate("ANH"):
    for (ks, t), (px, py) in pts[i].items():
        marker(svg, SHAPE[s], px, py, COLOR[s], f"{NAME[s]}, ks {ks}: {t:.1f} s, {t / ks:.4f} s per order")

callout(svg, xmap(51000), ymap(last("N", 51000)), f"N {pct(last('N', 51000), last('A', 51000))} against A", dx=-24, dy=-56)
callout(svg, xmap(100600), ymap(last("N", 100600)), f"N {pct(last('N', 100600), last('A', 100600))} against A", dx=22, dy=62)

legend(svg, X + PW, 70, [(NAME[s], COLOR[s]) for s in "ANH"])
bottom = Y + PH + 50
height = footnote(
    svg,
    ["A: hp f91c9c1e, multidouble 1613695a", "N: hp 1ec4def4, multidouble ac7628d", "#1119: multidouble 09f1118 + 55dacf2"],
    "dh370: i7-8700, 12 threads, 31 GB; dh610: i7-12700, 20 threads, 62 GB",
    ["dh370 load 4 to 9 (radstart jobs)", "A varies 10% run to run", "dh610: nice 19, load 12 to 15, forced inlining"],
    bottom, "https://github.com/nmoinvaz/choptuik-large-d-raw")
out = os.path.join(HERE, "time_vs_ks.svg")
open(out, "w").write(svg.finish(height))
print("wrote", out)
