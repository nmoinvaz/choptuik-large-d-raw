#!/usr/bin/env python3
"""#1156 stage 1b diagnosis: the D 40.02 dx 5e-5 run against the prediction written first (#1156 comment 7362507635),
and the fast part of its central signal against the coarser runs'.

    python3 d40_check.py STAGE1B_DIR [HP_DIR DATA_COMMIT]   # [--mutate]

Reads STAGE1B_DIR/runs/dd_D40_dx{4e-4,2e-4,1e-4,5e-5}.json and _central.npy (ell_vac_dd.py's records). Writes
STAGE1B_DIR/summary/d40_prediction.csv: the steps d1 = g(2e-4) - g(4e-4), d2 = g(1e-4) - g(2e-4), d3 = g(5e-5) - g(1e-4),
d2/d3, the largest |chi(0)| / A per dx, and the verdict of the written rule (pass: status 0 and 3 <= d2/d3 <= 4.5, that is g(5e-5) in [8315.9, 8342.4]).
Writes STAGE1B_DIR/summary/d40_fast.csv: per window of 0.25 in t and per dx, the largest |chi(0) - c(t)| / A, where c is
a cubic fitted by least squares to chi(0) over each sub-window of width 0.03 (the part of chi(0) faster than about 0.03).
With HP_DIR (holding hp/data_graphs.py) and DATA_COMMIT it draws STAGE1B_DIR/../graphs/d40_fast.svg.
--mutate: g(5e-5) is replaced by the predicted g(1e-4) + d2 / (d1/d2), which must pass. Exit 0 when the prediction
holds, 1 when it fails.
"""
import csv
import json
import math
import os
import sys

import numpy as np

st = sys.argv[1]
MUT = "--mutate" in sys.argv
args = [a for a in sys.argv[2:] if not a.startswith("--")]
DXS = ("4e-4", "2e-4", "1e-4", "5e-5")
rec = {dx: json.load(open(os.path.join(st, "runs", f"dd_D40_dx{dx}.json"))) for dx in DXS}
cen = {dx: np.load(os.path.join(st, "runs", f"dd_D40_dx{dx}_central.npy")) for dx in DXS}  # t, chi(0) / A
chimax = {dx: float(np.abs(cen[dx][:, 1]).max()) for dx in DXS}
g = {dx: rec[dx]["g"] for dx in DXS}
d1, d2 = g["2e-4"] - g["4e-4"], g["1e-4"] - g["2e-4"]
q = d1 / d2
if MUT:
    g["5e-5"] = g["1e-4"] + d2 / q
d3 = g["5e-5"] - g["1e-4"]
ratio = d2 / d3
ok = rec["5e-5"]["status"] == 0 and 3.0 <= ratio <= 4.5
lo, hi = g["1e-4"] + d2 / 4.5, g["1e-4"] + d2 / 3.0
os.makedirs(os.path.join(st, "summary"), exist_ok=True)
out = os.path.join(st, "summary", "d40_prediction" + ("_mutate" if MUT else "") + ".csv")
with open(out, "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["D", "g_4e-4", "g_2e-4", "g_1e-4", "g_5e-5", "t_g_5e-5", "status_5e-5", "d1", "d2", "d3", "d1_over_d2",
                "d2_over_d3", "predicted_g_5e-5", "pass_lo", "pass_hi", *(f"max_abs_chi_over_A_{dx}" for dx in DXS),
                "verdict"])
    w.writerow([rec["5e-5"]["D"], *(f"{g[dx]:.6f}" for dx in DXS), f"{rec['5e-5']['t_g']:.6f}", rec["5e-5"]["status"],
                f"{d1:.4f}", f"{d2:.4f}", f"{d3:.4f}", f"{q:.4f}", f"{ratio:.5f}", f"{g['1e-4'] + d2 / q:.2f}",
                f"{lo:.2f}", f"{hi:.2f}", *(f"{chimax[dx]:.2f}" for dx in DXS), "PASS" if ok else "FAIL"])
print(f"d1 {d1:.4f}, d2 {d2:.4f}, d3 {d3:.4f}; d2/d3 {ratio:.5f} (pass 3-4.5; g(5e-5) {g['5e-5']:.4f} against "
      f"[{lo:.2f}, {hi:.2f}]) -> {'PASS' if ok else 'FAIL'}")


def fast(t, x, a, b, w=0.03):
    m = 0.0
    for s0 in np.arange(a, b - 1e-12, w):
        s = (t >= s0) & (t < min(s0 + w, b))
        if s.sum() < 8:
            continue
        p = np.polyfit(t[s] - s0, x[s], 3)
        m = max(m, float(np.abs(x[s] - np.polyval(p, t[s] - s0)).max()))
    return m


bins = np.round(np.arange(0.0, 7.0, 0.25), 2)
fastv = {dx: [fast(cen[dx][:, 0], cen[dx][:, 1], a, a + 0.25) for a in bins] for dx in DXS}
if not MUT:
    with open(os.path.join(st, "summary", "d40_fast.csv"), "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["t_lo", "t_hi", *(f"fast_over_A_dx{dx}" for dx in DXS)])
        for k, a in enumerate(bins):
            w.writerow([f"{a:.2f}", f"{a + 0.25:.2f}", *(f"{fastv[dx][k]:.4e}" for dx in DXS)])
    for dx in DXS:
        print(f"dx {dx}: fast part max {max(fastv[dx]):.4g} (t window {bins[int(np.argmax(fastv[dx]))]:.2f})")

if len(args) >= 2 and not MUT:
    sys.path.insert(0, args[0])
    import data_graphs  # noqa: E402
    from data_graphs import INK, SERIES, SHAPES, Svg, axes, callout, footnote, legend, marker  # noqa: E402

    data_graphs.nice_log_ticks = lambda lo, hi: [10.0 ** e for e in range(math.ceil(math.log10(lo) - 1e-9),
                                                                          math.floor(math.log10(hi) + 1e-9) + 1)]
    svg = Svg(720)
    svg.text(16, 24, "D 40.02 in double-double: a fast part appears at dx 5e-5, 4 decades above the coarser grids'",
             size=14, fill=INK, weight="bold")
    svg.text(16, 42, "largest |χ(0) − local cubic over 0.03 in t| / A per window of 0.25; A = 1e-10, ell_vac_dd.py",
             size=11)
    x0, y0, wd, ht = 96, 70, 560, 300
    xm, ym = axes(svg, x0, y0, wd, ht, (0, 7), (1e-7, 1e2, "log"), "central proper time t",
                  "fast part of χ(0) / A", xfmt=lambda v: f"{v:g}",
                  yfmt=lambda v: f"1e{round(math.log10(v))}")
    for i, dx in enumerate(DXS):
        pts = [(a + 0.125, max(v, 1e-7)) for a, v in zip(bins, fastv[dx])]
        path = " ".join(f"{'M' if j == 0 else 'L'}{xm(px):.1f} {ym(py):.1f}" for j, (px, py) in enumerate(pts))
        svg.add(f'<path d="{path}" fill="none" stroke="{SERIES[i]}" stroke-width="2"/>')
        for px, py in pts:
            marker(svg, SHAPES[i], xm(px), ym(py), SERIES[i], f"dx {dx}: t {px:.3f}, fast part {py:.4g}")
    k = int(np.argmax(fastv["5e-5"]))
    callout(svg, xm(bins[k] + 0.125), ym(fastv["5e-5"][k]),
            f"dx 5e-5: {fastv['5e-5'][k]:.3g} at t {bins[k]:.2f}–{bins[k] + 0.25:.2f}", dx=-60, dy=60)
    legend(svg, x0 + wd, y0 + ht + 58, [(f"dx {dx}", SERIES[i]) for i, dx in enumerate(DXS)])
    hgt = footnote(svg, [f"choptuik-large-d-raw {args[1][:8]} I1156-macm3/stage1b/runs/dd_D40_dx*_central.npy",
                         "I1156-macm3/stage1b/summary/d40_fast.csv (code/d40_check.py)"],
                   "computed on macbook-air-m3 (Apple M3), l = 0, D 40.020065, eps 0.5, CFL 0.3", [], y0 + ht + 70)
    gd = os.path.join(st, "..", "graphs")
    os.makedirs(gd, exist_ok=True)
    open(os.path.join(gd, "d40_fast.svg"), "w").write(svg.finish(hgt))
    print("wrote", os.path.join(gd, "d40_fast.svg"))
sys.exit(0 if ok else 1)
