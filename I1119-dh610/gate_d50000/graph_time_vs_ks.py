"""#1119 step 1: residual time against ks, old and new multidouble build (one octo-double residual of form S).

Reads the logs beside it (and ../d6666_ks8600/), prints the table and writes time_vs_ks.svg.
    python3 graph_time_vs_ks.py
"""
import math
import os
import re

from data_graphs import (INK, INK_SOFT, SERIES, Svg, axes, callout, caption, better_hint, dodge_markers, footnote,
                         legend, marker, pct)

HERE = os.path.dirname(os.path.abspath(__file__))
LINE = re.compile(r"^ks (\d+): setup [\d.]+ s, residual ([\d.]+) s, .* maxrss (\d+) MB", re.M)

# (series label, D, build, log file); build gives the color, D the shape
RUNS = [
    ("D 50000, new", 50000, "new", "d50k_new27918.log"),
    ("D 50000, new", 50000, "new", "d50k_new51000.log"),
    ("D 50000, old", 50000, "old", "d50k_old27918.log"),
    ("D 6666, new", 6666, "new", "../d6666_ks8600/d6666_new.log"),
    ("D 6666, old", 6666, "old", "../d6666_ks8600/d6666_old.log"),
]


def load():
    rows = []
    for label, d, build, f in RUNS:
        m = LINE.search(open(os.path.join(HERE, f)).read())
        rows.append({"label": label, "D": d, "build": build, "ks": int(m[1]), "t": float(m[2]), "rss": int(m[3])})
    return rows


rows = load()
print(f"{'series':14} {'ks':>6} {'residual s':>11} {'s/order':>8} {'max RSS MB':>10}")
for r in rows:
    print(f"{r['label']:14} {r['ks']:6d} {r['t']:11.1f} {r['t'] / r['ks']:8.4f} {r['rss']:10d}")
new = {r["ks"]: r["t"] for r in rows if r["label"] == "D 50000, new"}
old = {r["ks"]: r["t"] for r in rows if r["label"] == "D 50000, old"}
slope = math.log(new[51000] / new[27918]) / math.log(51000 / 27918)
print(f"D 50000 ks 27918, new against old: {pct(new[27918], old[27918])}")
print(f"D 50000 new, ks 27918 to 51000: {new[51000] / new[27918]:.3f}x the time for {51000 / 27918:.3f}x the orders, "
      f"log-log slope {slope:.2f}")
o6, n6 = [r["t"] for r in rows if r["D"] == 6666 and r["build"] == "old"][0], \
    [r["t"] for r in rows if r["D"] == 6666 and r["build"] == "new"][0]
print(f"D 6666 ks 8600, new against old: {pct(n6, o6)}")

COLOR = {"new": SERIES[0], "old": SERIES[-1]}
SHAPE = {50000: "circle", 6666: "square"}
W, X, Y, PW, PH = 760, 96, 96, 560, 300
svg = Svg(W)
svg.text(16, 24, "Residual time against ks, old and new multidouble build", size=14, fill=INK, weight="bold")
svg.text(16, 42, "One octo-double residual of form S, 4 threads, 8 parts. Both axes log.", size=11)
xmap, ymap = axes(svg, X, Y, PW, PH, (5000, 100000, "log"), (300, 10000, "log"), "orders ks", "residual time (s)",
                  xfmt=lambda v: f"{int(v):,}", yfmt=lambda v: f"{int(v):,}")
better_hint(svg, X, Y, PW, PH, "right", "faster", reverse=True)

# guides from the new build's ks 27918 point to ks 51000: linear and quadratic in ks
x0, x1, t0 = xmap(27918), xmap(51000), new[27918]
for name, e in (("linear", 1), ("quadratic", 2)):
    y1 = ymap(t0 * (51000 / 27918) ** e)
    svg.add(f'<line x1="{x0:.1f}" y1="{ymap(t0):.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{INK_SOFT}" '
            f'stroke-width="1" stroke-dasharray="4 3"/>')
    svg.text(x1 + 18, y1 + (10 if e == 2 else 4), name, size=10)

order = [("D 50000, new", 0), ("D 50000, old", 1), ("D 6666, new", 2), ("D 6666, old", 3)]
pts = {i: {} for _, i in order}
for r in rows:
    pts[dict(order)[r["label"]]][r["ks"]] = (xmap(r["ks"]), ymap(r["t"]))
pts = dodge_markers(pts, step=13)
newline = sorted(pts[0].values())
svg.add('<polyline points="' + " ".join(f"{px:.1f},{py:.1f}" for px, py in newline) +
        f'" fill="none" stroke="{COLOR["new"]}" stroke-width="2"/>')
for r in rows:
    px, py = pts[dict(order)[r["label"]]][r["ks"]]
    marker(svg, SHAPE[r["D"]], px, py, COLOR[r["build"]],
           f"{r['label']}, ks {r['ks']}: {r['t']:.1f} s, {r['t'] / r['ks']:.4f} s per order, max RSS {r['rss']} MB")

callout(svg, xmap(27918), ymap(new[27918]), f"{pct(new[27918], old[27918])} against old", dx=34, dy=40)
callout(svg, xmap(51000), ymap(new[51000]), f"slope {slope:.2f} from ks 27918", dx=-30, dy=-34)

ly = 70
legend(svg, X + PW, ly, [("new build", COLOR["new"]), ("old build", COLOR["old"])])
sx = X + 10
for shape, label in ((SHAPE[50000], "D 50000"), (SHAPE[6666], "D 6666")):
    marker(svg, shape, sx, ly - 4, INK, label)
    svg.text(sx + 12, ly, label, size=11, fill=INK)
    sx += 90

bottom = Y + PH + 50
height = footnote(
    svg,
    ["new: multidouble release/5.1 0d9c688 (series tiling)", "old: multidouble 09f1118", "hp form S, HP_HORIZON_RELAXED=1"],
    "dh610: i7-12700, 20 threads, 62 GB, Fedora",
    ["one run per point on a shared machine, load not controlled", "no old-build run at ks 51000",
     "D 6666: no tiles, residuals bit-identical, so the gap is run to run"],
    bottom, "https://github.com/nmoinvaz/choptuik-large-d-raw")
out = os.path.join(HERE, "time_vs_ks.svg")
open(out, "w").write(svg.finish(height))
print("wrote", out)
