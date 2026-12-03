#!/usr/bin/env python3
"""The real-axis scan of the D = infinity perturbation map (#356, GAMMA.md 6.1): rho = sigma_min / sigma_max of S(lambda)
against lambda at M = 3 and 5, with the zero candidates of lam_scan.py, the refined zeros and the exact modes marked.

    python3 plot_lam_scan.py REPO SCAN.jsonl [REF.jsonl] [-o lam_scan.svg]
"""
import argparse
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lam_scan as L  # noqa: E402

REPO_URL = "https://github.com/nmoinvaz/choptuik-large-d"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo")
    ap.add_argument("scan")
    ap.add_argument("ref", nargs="?", default=None)
    ap.add_argument("-o", default=os.path.join(HERE, "lam_scan.svg"))
    a = ap.parse_args()
    sys.path.insert(0, os.path.join(a.repo, "hp"))
    from data_graphs import GRID, INK_SOFT, SERIES, Svg, axes, callout, caption, footnote, host_specs, legend, marker  # noqa: E501

    ev = L.load(a.scan)
    ref = [json.loads(l) for l in open(a.ref)] if a.ref and os.path.exists(a.ref) else []
    commit = subprocess.check_output(["git", "-C", a.repo, "rev-parse", "--short=8", "HEAD"], text=True).strip()
    Ms = sorted(ev)
    svg = Svg(940)
    y = caption(svg, 60, 40, "Real-axis scan of the D = ∞ perturbation map S(λ)",
                "ρ = σ_min/σ_max of the 2 × 2 Schur complement, steps of 0.1; the M = 3 and M = 5 curves coincide at this scale (M = 5 drawn over M = 3)")
    y += 28
    X, W, H = 100, 740, 380
    ylo, yhi = -11.0, 0.0
    sup = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
    tick = lambda v: "10" + str(int(round(v))).translate(sup)
    xm, ym0 = axes(svg, X, y, W, H, (0, 12), (ylo, yhi), "λ (growth rate, in units of the inverse time τ)",
                   "ρ = σ_min / σ_max of S(λ)", xfmt=lambda v: f"{v:g}", yfmt=tick)
    ym = lambda v: ym0(max(ylo, np.log10(v)))
    for e in range(int(ylo), 1):
        svg.line(X, ym0(e), X + W, ym0(e), GRID)
    for lam in (1.0, 2.0):
        svg.add(f'<line x1="{xm(lam):.1f}" y1="{y:.1f}" x2="{xm(lam):.1f}" y2="{y + H:.1f}" stroke="{INK_SOFT}" '
                f'stroke-width="1" stroke-dasharray="4 3"/>')
        svg.text(xm(lam) + 4, y + 14, f"λ = {lam:g}", size=10)
    for i, M in enumerate(Ms):
        pts = ev[M]
        lams = sorted(pts)
        d = " ".join(("M" if j == 0 else "L") + f"{xm(l):.1f},{ym(L.rho_of(pts[l]['S'])):.1f}" for j, l in enumerate(lams))
        svg.add(f'<path d="{d}" fill="none" stroke="{SERIES[i]}" stroke-width="2"/>')
        for lo, hi, kind in L.candidates(pts):
            l = lo if kind == "rho" else (lo + hi) / 2
            marker(svg, "circle", xm(l), ym(min(L.rho_of(pts[lo]["S"]), L.rho_of(pts[hi]["S"]))), SERIES[i],
                   f"M = {M}: zero candidate in [{lo:.2f}, {hi:.2f}] ({kind})")
        for r in [r for r in ref if r["M"] == M]:
            marker(svg, "diamond", xm(r["lam"]), ym(max(r["rho"], 10 ** ylo)), SERIES[i],
                   f"M = {M}: refined zero λ = {r['lam']:.6f}, ρ there {r['rho']:.1e}")
    legend(svg, X + W, y - 12, [(f"M = {M}", SERIES[i]) for i, M in enumerate(Ms)] + [("candidates (circles), refined zeros (diamonds)", INK_SOFT)])
    for M in Ms:
        for r in [r for r in ref if r["M"] == M and abs(r["lam"] - 2.0) < 0.1]:
            callout(svg, xm(r["lam"]), ym(max(r["rho"], 10 ** ylo)), f"M = {M}: λ* = {r['lam']:.5f}", dx=70, dy=-40 - 20 * (M == 5))
    srcs = [f"solver/inner_pert/first_order_hier.py sch_lam at {commit}", "lam_scan.py, raw folder I356-dh610"]
    height = footnote(svg, srcs, host_specs(), [], y + H + 50, REPO_URL)
    open(a.o, "w").write(svg.finish(height))
    print("wrote", a.o)


if __name__ == "__main__":
    main()
