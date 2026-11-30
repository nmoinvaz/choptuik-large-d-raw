"""#1119 step 3: quad-double (4-part) Jacobian of form S: per thread and shared from the one- and four-column profiles
at the largest ks, the 8-thread Jacobian against them, and the peak at the ladder's ks and the thread count that fits.

    python3 qd_fit.py PROFDIR [OUTDIR [RESID51000.json]]

With OUTDIR it also writes mem_vs_threads_qd.svg: peak against threads at ks 51000, 100600 and 190000, the model of both builds
and the measured points. Measured: D 100000's 4-part Jacobian (8 threads, hp d40a9c62, no rings; the working set of
I1098-win2/ladder/D100000/mem.log, in GiB: mem_watch.ps1 divides by 1GB), and the octo-double residual on 4 threads at ks
51000 (I1119-dh370) and ks 100600 (t56, #1121, 7876 MiB, tiled).
"""
import json
import os
import sys

from data_graphs import INK, INK_SOFT, SERIES, Svg, axes, better_hint, callout, caption, footnote, legend, marker

M, G = 2**20, 2**30
d = sys.argv[1]
ks_fit = 2400
LIM = (("win2 80 GiB", 80), ("dh610 50 GiB", 50))
mod = {}
for b, name in (("new", "rings"), ("win", "rings + window")):
    p1 = json.load(open(f"{d}/rxq_hz_{b}_S13_t1_ks{ks_fit}.json"))["table"]["peak"] / M
    p4 = json.load(open(f"{d}/rxq_hz_{b}_S13_t4_ks{ks_fit}.json"))["table"]["peak"] / M
    per = (p4 - p1) / 3 * 1024 / ks_fit
    sh = p1 * 1024 / ks_fit - per
    j = json.load(open(f"{d}/rxq_jac_{b}_S13_t8_ks{ks_fit}.json"))["jacobian"]["peak"] / M * 1024 / ks_fit
    mod[name] = (per, sh)
    print(f"{name:15} per thread {per:5.1f}  shared {sh:5.1f}  KiB/order; model at 8 threads {sh + 8 * per:6.1f}, "
          f"measured 8-thread Jacobian {j:6.1f} ({100 * (j - sh - 8 * per) / (sh + 8 * per):+.1f}%)")
print()
print(f"{'ks':>7} {'build':15} " + " ".join(f"{'T=' + str(t):>6}" for t in (1, 2, 4, 8, 16)) + "  GiB; largest T under " + ", ".join(n for n, _ in LIM))
for ks in (100600, 190000):
    for name, (per, sh) in mod.items():
        g = lambda t: (sh + t * per) * ks / G * 1024  # KiB per order x orders / 2^20 KiB per GiB
        fits = []
        for _, lim in LIM:
            t = 0
            while g(t + 1) <= lim:
                t += 1
            fits.append(t)
        print(f"{ks:7d} {name:15} " + " ".join(f"{g(t):6.1f}" for t in (1, 2, 4, 8, 16)) + "  " + ", ".join(map(str, fits)))

if len(sys.argv) > 2:
    KSS = (51000, 100600, 190000)
    resid51 = json.load(open(sys.argv[3]))["residual"]["peak"] / G  # I1119-dh370/out/rx_resid_new_S20_t4_ks51000_ks51000.json
    meas = {  # ks: (threads, GiB, label, shape, color)
        51000: [(4, resid51, "octo residual, 4 threads, measured", "square", SERIES[3])],
        100600: [(8, 50.6, "D 100000 Jacobian, 8 threads, measured", "diamond", SERIES[2]),
                 (4, 7876 / 1024, "octo residual, 4 threads, measured", "square", SERIES[3])],
    }
    TMAX, YMAX = 32, 100.0
    W, PW, PH, X0, Y0, GAP = 1000, 250, 250, 66, 92, 58
    svg = Svg(W)
    svg.text(16, 22, "4-part Jacobian of form S: peak memory against threads", size=14, fill=INK, weight="bold")
    svg.text(16, 40, "modeled from one- and four-column profiles at D 1291, ks <= 2400, linear in ks; no base; the Jacobian peaks "
             "when every thread holds a horizon column", size=11)
    for i, ks in enumerate(KSS):
        x = X0 + i * (PW + GAP)
        caption(svg, x, Y0 - 6, f"ks {ks:,}" + (" (projection)" if ks == 190000 else ""), "")
        xm, ym = axes(svg, x, Y0 + 14, PW, PH, (1, TMAX), (0, YMAX), "threads", "peak memory (GiB, lower is better)",
                      xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:g}")
        for name, lim in LIM:
            svg.add(f'<line x1="{x}" y1="{ym(lim):.1f}" x2="{x + PW}" y2="{ym(lim):.1f}" stroke="{INK_SOFT}" stroke-width="1" '
                    f'stroke-dasharray="5 4"/>')
            svg.text(x + PW - 4, ym(lim) - 4, name, size=10, anchor="end")
        for (name, (per, sh)), color in zip(mod.items(), (SERIES[1], SERIES[0])):
            g = lambda t: (sh + t * per) * ks / G * 1024
            pts = []
            for t in range(1, TMAX + 1):
                if g(t) > YMAX:
                    f = (YMAX - g(t - 1)) / (g(t) - g(t - 1)) if t > 1 else 0
                    pts.append((xm(t - 1 + f), ym(YMAX)))
                    break
                pts.append((xm(t), ym(g(t))))
            svg.add(f'<polyline points="{" ".join(f"{px:.1f},{py:.1f}" for px, py in pts)}" fill="none" stroke="{color}" '
                    f'stroke-width="2.5"/>')
            for t in (1, 2, 4, 8, 16, 32):
                if g(t) <= YMAX:
                    marker(svg, "circle", xm(t), ym(g(t)), color, f"{name}, model: {t} threads, ks {ks:,}: {g(t):.1f} GiB")
        for t, v, label, shape, color in meas.get(ks, []):
            marker(svg, shape, xm(t), ym(v), color, f"{label}, ks {ks:,}: {v:.1f} GiB")
        if ks == 100600:
            callout(svg, xm(8), ym(50.6), "50.6 GiB measured", dx=24, dy=64)
        if ks == 190000:
            rings, win = mod["rings"], mod["rings + window"]
            callout(svg, xm(8), ym((rings[1] + 8 * rings[0]) * ks / G * 1024), "88 GiB: over win2", dx=-34, dy=-12)
            callout(svg, xm(8), ym((win[1] + 8 * win[0]) * ks / G * 1024), "63 GiB: fits", dx=36, dy=44)
        if ks == KSS[-1]:
            better_hint(svg, x, Y0 + 14, PW, PH, "right", label="smaller", reverse=True)
    legend(svg, W - 16, 62, [("rings", SERIES[1]), ("rings + window", SERIES[0]),
                             ("D 100000 Jacobian, measured", SERIES[2]), ("octo residual, 4 threads, measured", SERIES[3])])
    body = Y0 + 14 + PH + 48
    height = footnote(svg, ["multidouble 6.2.1 + ac8b4ac (measured at 064ef0b)", "choptuik hp 2754a60e", "profiles: I1119-win2/prof (D 1291, state S13, 4 parts)"],
                      "win2: Core Ultra 7 265K, 96 GB, Windows 11; allocations of at least 1 MiB",
                      ["ks 51,000 and above is the model; measured at ks 300 to 2,400", "ks 190,000: no run, projection only",
                       "D 100000's run used hp d40a9c62 (no rings)"], body,
                      "https://github.com/nmoinvaz/choptuik-large-d/issues/1119")
    open(os.path.join(sys.argv[2], "mem_vs_threads_qd.svg"), "w").write(svg.finish(height))
    print("\nwrote", os.path.join(sys.argv[2], "mem_vs_threads_qd.svg"))
