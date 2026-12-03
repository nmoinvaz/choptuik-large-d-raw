"""#1135 head: user CPU time of each kernel check `chk_<family>_<nu>` of DSS/Route3HeadChecks.lean, one Lean process
with one thread per check (run_timing.sh, timing.log), against nu. Each file imports DSS.Route3HeadKernel and decides
one check; the dashed line is the mean user time of the baselines (base.lean, the same import and no check), so the
check's own cost is the distance above that line. Sys time, mostly the import's page faults, moved with the machine's
load (9 to 12 s for the import alone, 6 to 23 s across the checks) and is printed but not drawn. Standard library and hp/data_graphs.py only.

    python3 plot_timing.py <worktree commit> [timing.log] [head_timing.svg]
"""
import math
import re
import sys

sys.path.insert(0, "/Users/nathan/Source/choptuik-1135/hp")
from data_graphs import INK_SOFT, SERIES, Svg, axes, better_hint, callout, caption, footnote, host_specs, legend, marker  # noqa

SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def main():
    commit = sys.argv[1]
    log = sys.argv[2] if len(sys.argv) > 2 else "timing.log"
    out = sys.argv[3] if len(sys.argv) > 3 else "head_timing.svg"
    fam, base, head, machine, loads = {"minus": [], "zero": [], "plus": []}, [], "", "", []
    for line in open(log, encoding="utf-8"):
        if m := re.match(r"\S+ \S+ start (\S+) ?(.*)$", line):
            head, machine = head or m.group(1), machine or m.group(2)
        m = re.match(r"(\S+) \S+ exit (\d+) real (\S+) user (\S+) sys (\S+) load (\S+)", line)
        if not m:
            continue
        name, e = m.group(1), int(m.group(2))
        assert e == 0, line
        user, sys_ = float(m.group(4)), float(m.group(5))
        loads.append(float(m.group(6)))
        if name.startswith("base"):
            base.append((name, user, sys_))
        else:
            k, n = name.rsplit("_", 1)
            fam[k].append((int(n), user, sys_))
    assert base and all(fam.values()), "a family or the baselines are missing"
    b = sum(u for _, u, _ in base) / len(base)
    print("baselines (user, sys):", ", ".join("%s %.2f %.2f" % t for t in base), "; mean user %.2f s" % b)
    for k, v in fam.items():
        print(k, "user", " ".join("%d:%.1f" % (n, u) for n, u, _ in v))
        print(k, "user+sys", " ".join("%d:%.1f" % (n, u + s) for n, u, s in v))
    us = [(k, n, u) for k, v in fam.items() for n, u, _ in v]
    print("checks %d; user total %.1f s, largest %.1f s (%s %d); user+sys total %.1f s, largest %.1f s" % (
        len(us), sum(u for *_, u in us), max(u for *_, u in us), *max(us, key=lambda t: t[2])[:2],
        sum(u + s for v in fam.values() for _, u, s in v), max(u + s for v in fam.values() for _, u, s in v)))
    fam = {k: [(n, u) for n, u, _ in v] for k, v in fam.items()}

    svg = Svg(840)
    x0, w, h = 96, 680, 300
    y = caption(svg, 16, 24, "User CPU time of each kernel check of the head against ν",
                "user seconds of one Lean process with one thread, deciding chk_<family>_<ν> "
                "(decide +kernel); dashed: the import alone")
    vals = [c for v in fam.values() for _, c in v] + [u for _, u, _ in base]
    lo, hi = 10.0 ** math.floor(math.log10(min(vals))), 10.0 ** math.ceil(math.log10(max(vals)))
    xm, ym = axes(svg, x0, y, w, h, (1, 31), (lo, hi, "log"), "ν (odd)", "user CPU time (s)",
                  xfmt=lambda v: "%g" % v, yfmt=lambda v: "%g" % v)
    if True:
        svg.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1.5" '
                'stroke-dasharray="6 4"/>' % (x0, ym(b), x0 + w, ym(b), INK_SOFT))
        callout(svg, x0 + w - 40, ym(b), "import alone: %.1f s" % b, dx=-20, dy=24)
    names = {"minus": ("μ = ν − 2", SERIES[0], "circle"), "zero": ("μ = ν", SERIES[1], "square"),
             "plus": ("μ = ν + 2", SERIES[2], "diamond")}
    for k, (label, color, shape) in names.items():
        pts = fam[k]
        if not pts:
            continue
        svg.add('<polyline fill="none" stroke="%s" stroke-width="1.5" points="%s"/>' % (
            color, " ".join("%.1f,%.1f" % (xm(n), ym(c)) for n, c in pts)))
        for n, c in pts:
            marker(svg, shape, xm(n), ym(c), color, "%s, ν %d: %.1f s" % (label, n, c))
    top = max(((k, n, c) for k, v in fam.items() for n, c in v), key=lambda t: t[2])
    callout(svg, xm(top[1]), ym(top[2]), "%s, ν %d: %.0f s" % (names[top[0]][0], top[1], top[2]), dx=-60, dy=10)
    legend(svg, x0 + w, y - 12, [names[k][:2] for k in names])
    better_hint(svg, x0, y, w, h, where="right", label="faster", reverse=True)
    height = footnote(svg, ["timing.log at %s" % commit[:8], "raw I1135-mac/head/timing"],
                      host_specs(), ["a shared machine, load average %.0f to %.0f during the run, nice 10; sys time, mostly the import's, "
                          "is left out" % (min(loads), max(loads))], y + h + 44, repo_url="https://github.com/nmoinvaz/choptuik-large-d")
    open(out, "w").write(svg.finish(height))
    print("wrote " + out)


if __name__ == "__main__":
    main()
