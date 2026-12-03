"""#1135 head scope: two panels in one SVG. Top: the relative radius of the head sum H_nu(nu) against nu, for omega
enclosed to 1e-20, 1e-40, 1e-60 and at 512 bits (prec_probe2.log). Bottom: e^(-0.736 nu) G_mu(nu) / Lambda_head_mu,
B7's closed form against the head constant (g_split.log). Standard library and hp/data_graphs.py only.

    python3 plot_scope.py <worktree commit> [head_scope.svg]
"""
import math
import re
import sys

sys.path.insert(0, "/Users/nathan/Source/choptuik-1135/hp")
from data_graphs import INK, INK_SOFT, SERIES, Svg, axes, better_hint, callout, caption, footnote, legend, marker  # noqa

SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def sci(v):
    e = round(math.log10(v))
    if abs(v - 10 ** e) <= 1e-9 * 10 ** e:
        return "1" if e == 0 else "10" + str(e).translate(SUP)
    e = math.floor(math.log10(v))
    return "%d×10%s" % (round(v / 10 ** e), str(e).translate(SUP))


def main():
    commit = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else "head_scope.svg"
    prec = {}
    for line in open("prec_probe2.log"):
        m = re.match(r"nu\s+(\d+)\s+(.*?)\s+[\d.]+ s$", line)
        if not m:
            continue
        nu = int(m.group(1))
        for key, val in re.findall(r"(\d+/\S+) (\S+)", m.group(2)):
            if val != "nan":
                prec.setdefault(key, []).append((nu, float(val)))
    lam = dict(re.findall(r'"(\w)": arb\("([\d.]+)"\)', open("g_split.py").read()))
    gs = {k: [] for k in "m0p"}
    for line in open("g_split.log"):
        m = re.match(r"nu\s+(\d+)\s+m (\S+) \(\S+\)\s+0 (\S+) \(\S+\)\s+p (\S+) \(\S+\)", line)
        if m:
            nu = int(m.group(1))
            for k, v in zip("m0p", m.groups()[1:]):
                gs[k].append((nu, float(v) / float(lam[k])))

    svg = Svg(720)
    x0, w = 96, 560
    y = caption(svg, 16, 24, "Relative radius of the head sum H against ν (μ = ν), by how well ω is known",
                "the exact recursion over j < max(2ν, 10) in arb at 512 bits; a missing point is a ball that "
                "lost every digit (nan)")
    h1 = 250
    xm, yl = axes(svg, x0, y, w, h1, (0, 100), (-160, 0), "ν (odd)", "relative radius of H",
                  xfmt=lambda v: "%g" % v, yfmt=lambda v: sci(10.0 ** v))
    ym = lambda v: yl(math.log10(v))  # noqa: E731
    series = [("512/1e-20", "ω ± 10⁻²⁰ (Mathlib's π)", SERIES[0], "circle"),
              ("512/1e-40", "ω ± 10⁻⁴⁰", SERIES[1], "square"),
              ("512/1e-60", "ω ± 10⁻⁶⁰", SERIES[2], "diamond"),
              ("512/None", "ω at 512 bits", SERIES[9], "triangle")]
    for key, label, color, shape in series:
        pts = prec[key]
        svg.add('<polyline fill="none" stroke="%s" stroke-width="1.5" points="%s"/>' % (
            color, " ".join("%.1f,%.1f" % (xm(n), ym(v)) for n, v in pts)))
        for n, v in pts:
            marker(svg, shape, xm(n), ym(v), color, "%s, ν %d: %.1e" % (label, n, v))
    legend(svg, x0 + w, y - 12, [(lab, c) for _, lab, c, _ in series])
    v21 = dict(prec["512/1e-20"])[21]
    callout(svg, xm(21), ym(v21), "ν 21: %.1e" % v21, dx=-30, dy=-34)
    v41 = dict(prec["512/1e-20"])[41]
    callout(svg, xm(41), ym(v41), "ν 41: %.2f, Plan B stops before" % v41, dx=26, dy=30)
    better_hint(svg, x0, y, w, h1, where="right", label="fewer digits lost", reverse=True)

    y2 = y + h1 + 60
    y2 = caption(svg, 16, y2, "B7's closed form G against the head constant: e^(−0.736ν) G_μ(ν) / Λ^head_μ",
                 "at or below 1 (line), the closed form alone bounds the head; Plan B runs the exact "
                 "recursion in Lean below the first such ν")
    h2 = 230
    xm2, yl2 = axes(svg, x0, y2, w, h2, (5, 43), (-8, 8), "ν (odd)", "e^(−0.736ν) G / Λ^head",
                    xfmt=lambda v: "%g" % v, yfmt=lambda v: sci(10.0 ** v))
    ym2 = lambda v: yl2(math.log10(v))  # noqa: E731
    svg.line(x0, ym2(1), x0 + w, ym2(1), INK)
    names = {"m": ("μ = ν − 2", SERIES[0], "circle"), "0": ("μ = ν", SERIES[1], "square"),
             "p": ("μ = ν + 2", SERIES[2], "diamond")}
    for k in "m0p":
        label, color, shape = names[k]
        pts = gs[k]
        svg.add('<polyline fill="none" stroke="%s" stroke-width="1.5" points="%s"/>' % (
            color, " ".join("%.1f,%.1f" % (xm2(n), ym2(v)) for n, v in pts)))
        for n, v in pts:
            marker(svg, shape, xm2(n), ym2(v), color, "%s, ν %d: %.3e" % (label, n, v))
        first = next(n for n, v in pts if v <= 1)
        fv = dict(pts)[first]
        dy = {"m": 40, "0": -40, "p": -36}[k]
        dx = {"m": -40, "0": -50, "p": 30}[k]
        callout(svg, xm2(first), ym2(fv), "%s: ν %d" % (label, first), dx=dx, dy=dy)
    legend(svg, x0 + w, y2 - 12, [names[k][:2] for k in "m0p"])
    better_hint(svg, x0, y2, w, h2, where="right", label="closed form suffices", reverse=True)
    height = footnote(svg, ["prec_probe2.py, g_split.py at %s" % commit, "python-flint arb",
                            "raw I1135-mac/head"],
                      "", [], y2 + h2 + 44, repo_url="https://github.com/nmoinvaz/choptuik-large-d")
    open(out, "w").write(svg.finish(height))
    print("wrote " + out)


if __name__ == "__main__":
    main()
