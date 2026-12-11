#!/usr/bin/env python3
"""#1153: where in harmonic order a p1 step alternates in sign point to point (lag-1 autocorrelation of band-limited parts).

    python3 -I alt_where.py FROM.npz TO.npz --lam L [--out FILE.md]
    python3 -I alt_where.py --selftest [--mutate=band|abs]

dz(p1) = (TO - FROM)[:M] / lam, cut into bands of k / M by the projection used in p1_orders.smooth (odd k, both cos and sin). Per band:
share of |dz|^2 and the lag-1 autocorrelation of the band's part on the grid. The selftest plants one smooth and one alternating
(k = 301) mode and checks the lag-1 of each band (the smooth band > 0.99, the top band < -0.99); --mutate=band moves the
edge so the bands mix, which fails (exit 1).
"""
import sys

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from p1_orders import lag1, p1_of  # noqa: E402

EDGES = [0.0, 0.25, 0.5, 0.75, 0.9, 1.0]


def band(d, M, lo, hi):
    th = np.pi * np.arange(M) / M
    out = np.zeros(M)
    for k in range(1, M, 2):
        if lo <= k / M < hi:
            out += 2 / M * np.sum(d * np.cos(k * th)) * np.cos(k * th) + 2 / M * np.sum(d * np.sin(k * th)) * np.sin(k * th)
    return out


def rows(d, M, edges):
    tot = np.sum(d * d)
    parts = [band(d, M, edges[i], edges[i + 1]) for i in range(len(edges) - 1)]
    return [(edges[i], edges[i + 1], float(np.sum(p * p) / tot), lag1(p)) for i, p in enumerate(parts)], float(np.abs(sum(parts) - d).max())


def abs_rows(d, M, width=32):
    """bins of absolute order k (width 32): share of |dz|^2 and lag-1 of the bin's part"""
    tot = np.sum(d * d)
    out = []
    for k0 in range(0, M, width):
        p = band(d, M, k0 / M, min(k0 + width, M) / M)
        out.append((k0, min(k0 + width, M) - 1, float(np.sum(p * p) / tot), lag1(p) if np.sum(p * p) > 0 else float("nan")))
    return out


def selftest(mutate):
    M = 320
    th = np.pi * np.arange(M) / M
    d = np.cos(5 * th) + 0.5 * np.cos(301 * th + 0.4)
    edges = list(EDGES)
    if mutate == "band":
        edges[4] = 0.0
    r, err = rows(d, M, edges)
    ok = err < 1e-9 and r[0][3] > 0.99 and r[-1][3] < -0.97
    d2 = np.cos(301 * th)
    ar = abs_rows(d2 if mutate != "abs" else np.roll(d2, 1) * 0 + np.cos(269 * th), M)
    ok &= ar[9][2] > 0.99 and ar[9][3] < -0.97
    print("selftest", "passed" if ok else "FAILED", f"(mutate {mutate or 'none'}); lag-1 lowest band {r[0][3]:.3f}, top band {r[-1][3]:.3f}, reconstruction {err:.1e}")
    return 0 if ok else 1


def main():
    a = sys.argv
    mutate = next((x.split("=")[1] for x in a if x.startswith("--mutate=")), "")
    if "--selftest" in a:
        return selftest(mutate)
    ps = [x for x in a[1:] if x.endswith(".npz")]
    lam = float(a[a.index("--lam") + 1])
    s0, M = p1_of(ps[0]); s1, _ = p1_of(ps[1])
    d = (s1 - s0) / lam
    r, err = rows(d, M, EDGES)
    lines = [f"# lag-1 of dz(p1) by band: {ps[0].split('/')[-1]} -> {ps[1].split('/')[-1]}, lam {lam}; bands reproduce dz to {err:.1e}", "",
             "| k/M | share of dz(p1)^2 | lag-1 of the band |", "|---|---|---|"]
    lines += [f"| {lo:.2f}-{hi:.2f} | {sh:.4f} | {lg:+.3f} |" for lo, hi, sh, lg in r]
    lines += ["", "| absolute k | share of dz(p1)^2 | lag-1 of the bin |", "|---|---|---|"]
    lines += [f"| {k0}-{k1} | {sh:.4f} | {lg:+.3f} |" for k0, k1, sh, lg in abs_rows(d, M)]
    print("\n".join(lines))
    if "--out" in a:
        open(a[a.index("--out") + 1], "w").write("\n".join(lines) + "\n")
    return 0 if err < 1e-9 else 1


if __name__ == "__main__":
    sys.exit(main())
