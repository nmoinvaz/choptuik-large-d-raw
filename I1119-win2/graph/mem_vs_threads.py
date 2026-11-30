"""#1119 step 3: peak memory of the horizon series of form S against the thread count, at ks 51000, 100000 and 190000.

    python3 mem_vs_threads.py PROFDIR OUTDIR [--base=KS:GIB,KS:GIB,...]

PROFDIR holds the memprof JSON of ks_memcols.py (one Jacobian column task per thread, memory read by the allocator
profile in hp/src/memprof.rs, allocations of at least 1 MiB):

    rx_hz_<build>_<state>_t<T>[_big]_ks<ks>.json   relaxed products (HP_HORIZON_RELAXED=1), build new = rings, win = rings + window
    hz_new_<state>_t<T>_ks<ks>.json                term by term (HP_HORIZON_RELAXED unset, quadratic in ks)

Model per build, from the largest ks that has both one and four columns: peak(T) = shared + T x per thread, both linear in
ks. The fit is printed with the measured one-column rows at larger ks as a check. --base adds a constant in GiB per ks (the
Jacobian's matrix and the other columns, not measured here); the default is 0, so the numbers are the horizon part only.
Writes mem_vs_threads.svg (peak against threads) and mem_per_order.svg (KiB per order against ks: the linearity check).
"""
import glob
import json
import os
import re
import sys

from data_graphs import GRID, INK, INK_SOFT, SERIES, Svg, axes, better_hint, caption, footnote, legend, marker, callout

pos = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
profdir, outdir = pos[0], pos[1]
base = {int(k): float(v) for k, v in (kv.split(":") for kv in opt.get("base", "").split(",") if kv)}
KSS = (51000, 100000, 190000)
LIMITS = (("win2 80 GB", 80.0), ("dh610 50 GB", 50.0))
FAMILIES = (  # label, glob prefix, color slot (the baseline takes the neutral last slot)
    ("relaxed, window", "rx_hz_win", SERIES[0]),
    ("relaxed, no window", "rx_hz_new", SERIES[1]),
    ("term by term (default)", "hz_new", SERIES[9]),
)


def rows(prefix):
    """(T, ks, big, peak MiB, seconds) of the whole-column rows (not the one-column-on-T-threads _c1 rows)."""
    out = []
    for f in sorted(glob.glob(os.path.join(profdir, f"{prefix}_S[12][30]_t*_ks*.json"))):
        m = re.match(re.escape(prefix) + r"_S(?:13|20)_t(\d+)(_c1|_big)?_ks(\d+)\.json", os.path.basename(f))
        if not m or m[2] == "_c1":
            continue
        j = json.load(open(f))
        if len(j["cols"]) != int(m[1]):
            continue
        out.append((int(m[1]), int(m[3]), m[2] == "_big", j["table"]["peak"] / 2**20, j["seconds"]))
    return out


def fit(rs):
    """per thread and shared in KiB per order from the smallest and the largest T at the largest ks that has both"""
    by = {}
    for t, ks, big, mib, s in rs:
        by.setdefault(ks, {})[t] = mib
    ks = max(k for k, v in by.items() if len(v) > 1)
    ts = sorted(by[ks])
    t0, t1 = ts[0], ts[-1]
    per = (by[ks][t1] - by[ks][t0]) / (t1 - t0)
    return ks, per * 1024 / ks, (by[ks][t0] - t0 * per) * 1024 / ks


models = {}
print(f"{'family':24} {'fit at ks':>9} {'per thread':>11} {'shared':>8}  KiB/order    one-column check")
for label, prefix, color in FAMILIES:
    rs = rows(prefix)
    ks, per, sh = fit(rs)
    chk = [(k, mib * 1024 / k, per + sh) for t, k, big, mib, s in rs if t == 1 and k > ks]
    models[label] = (per, sh, color, rs)
    print(f"{label:24} {ks:9d} {per:11.1f} {sh:8.1f}  " + "; ".join(f"ks {k}: measured {m:.1f} vs model {p:.1f} ({100 * (m - p) / p:+.1f}%)" for k, m, p in chk))


def gib(per, sh, ks, t, b=0.0):
    return b + (sh + t * per) * ks / 2**20


print()
print(f"{'ks':>7} {'family':24} " + " ".join(f"{'T=' + str(t):>7}" for t in (1, 2, 4, 8, 16, 32)) + "   GiB; largest T under " + ", ".join(n for n, _ in LIMITS))
for ks in KSS:
    for label, (per, sh, color, _) in models.items():
        fits = []
        for _, lim in LIMITS:
            t = 0
            while gib(per, sh, ks, t + 1, base.get(ks, 0.0)) <= lim:
                t += 1
            fits.append(t)
        print(f"{ks:7d} {label:24} " + " ".join(f"{gib(per, sh, ks, t, base.get(ks, 0.0)):7.1f}" for t in (1, 2, 4, 8, 16, 32)) + "   " + ", ".join(str(t) for t in fits))

# figure 1: three panels, peak against threads
TMAX, YMAX = 32, 100.0
W, PW, PH, X0, Y0, GAP = 1000, 250, 250, 66, 92, 58
svg = Svg(W)
svg.text(16, 22, "Horizon series of form S: peak memory against threads", size=14, fill=INK, weight="bold")
svg.text(16, 40, "one Jacobian column task per thread; modeled from allocator profiles at D 1291, linear in ks"
         + ("" if base else "; the Jacobian matrix and the other columns are not included"), size=11)
for i, ks in enumerate(KSS):
    x = X0 + i * (PW + GAP)
    caption(svg, x, Y0 - 6, f"ks {ks:,}", "")
    xm, ym = axes(svg, x, Y0 + 14, PW, PH, (1, TMAX), (0, YMAX), "threads", "peak memory (GiB, lower is better)",
                  xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:g}")
    for name, lim in LIMITS:
        svg.add(f'<line x1="{x}" y1="{ym(lim):.1f}" x2="{x + PW}" y2="{ym(lim):.1f}" stroke="{INK_SOFT}" stroke-width="1" '
                f'stroke-dasharray="5 4"/>')
        svg.text(x + PW - 4, ym(lim) - 4, name, size=10, anchor="end")
    for label, (per, sh, color, _) in models.items():
        b = base.get(ks, 0.0)
        pts = []
        for t in range(1, TMAX + 1):
            v = gib(per, sh, ks, t, b)
            if v > YMAX:
                prev = gib(per, sh, ks, t - 1, b) if t > 1 else v
                f = (YMAX - prev) / (v - prev) if v != prev else 0
                pts.append((xm(t - 1 + f), ym(YMAX)))
                break
            pts.append((xm(t), ym(v)))
        svg.add(f'<polyline points="{" ".join(f"{px:.1f},{py:.1f}" for px, py in pts)}" fill="none" stroke="{color}" '
                f'stroke-width="2.5"/>')
        for t in (1, 2, 4, 8, 16, 32):
            v = gib(per, sh, ks, t, b)
            if v <= YMAX:
                marker(svg, "circle", xm(t), ym(v), color, f"{label}: {t} threads, ks {ks:,}: {v:.1f} GiB")
    if ks == KSS[-1]:  # the thread count the window build fits in win2's 80 GiB
        for label, dx, dy in (("relaxed, window", 30, 40),):
            per, sh, _, _ = models[label]
            t = 0
            while gib(per, sh, ks, t + 1, base.get(ks, 0.0)) <= LIMITS[0][1]:
                t += 1
            callout(svg, xm(t), ym(gib(per, sh, ks, t, base.get(ks, 0.0))), f"{t} threads fit win2", dx=dx, dy=dy)
        better_hint(svg, x, Y0 + 14, PW, PH, "right", label="smaller", reverse=True)
legend(svg, W - 16, 62, [(l, c) for l, (_, _, c, _) in models.items()])
body = Y0 + 14 + PH + 48
height = footnote(svg, ["multidouble 6.2.1 + ac8b4ac (measured at 064ef0b)", "choptuik hp 2754a60e", "profiles: I1119-win2/prof (D 1291, state S13)"],
                  "win2: Core Ultra 7 265K, 96 GB, Windows 11; allocations of at least 1 MiB",
                  ["ks 51,000 and above is the model; measured at ks 300 to 9,600"] + ([] if base else ["no base: the matrix and other columns are left out"]),
                  body, "https://github.com/nmoinvaz/choptuik-large-d/issues/1119")
open(os.path.join(outdir, "mem_vs_threads.svg"), "w").write(svg.finish(height))

# figure 2: per order against ks, one-column rows (peak / ks): flat means linear in ks
svg = Svg(720)
svg.text(16, 22, "Peak memory per series order of one horizon column against ks", size=14, fill=INK, weight="bold")
svg.text(16, 40, "one column on one thread; a flat line is memory linear in ks", size=11)
xm, ym = axes(svg, 70, 70, 600, 260, (200, 20000, "log"), (0, 160), "ks (series orders, log)", "peak per order (KiB, lower is better)",
              xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:g}")
for label, (per, sh, color, rs) in models.items():
    pts = sorted((k, mib * 1024 / k) for t, k, big, mib, s in rs if t == 1)
    svg.add(f'<polyline points="{" ".join(f"{xm(k):.1f},{ym(v):.1f}" for k, v in pts)}" fill="none" stroke="{color}" stroke-width="2"/>')
    for k, v in pts:
        marker(svg, "circle", xm(k), ym(v), color, f"{label}: ks {k}: {v:.1f} KiB per order")
legend(svg, 704, 56, [(l, c) for l, (_, _, c, _) in models.items()])
height = footnote(svg, ["multidouble 6.2.1 + ac8b4ac (measured at 064ef0b)", "choptuik hp 2754a60e"],
                  "win2: Core Ultra 7 265K, 96 GB, Windows 11", [], 70 + 260 + 48,
                  "https://github.com/nmoinvaz/choptuik-large-d/issues/1119")
open(os.path.join(outdir, "mem_per_order.svg"), "w").write(svg.finish(height))
print("\nwrote", os.path.join(outdir, "mem_vs_threads.svg"), "and mem_per_order.svg")
