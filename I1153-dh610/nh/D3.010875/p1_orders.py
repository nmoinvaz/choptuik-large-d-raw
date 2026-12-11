#!/usr/bin/env python3
"""#1153: p1's harmonics by order k: the state's amplitudes and a Newton step's, from saved states (no solve).

    python3 -I p1_orders.py STATE.npz FROM.npz TO.npz --lam 0.125 [--bins 10] [--hp DIR] [--out PREFIX]
    python3 -I p1_orders.py --selftest [--mutate=bins|lam]

p1 is the first block of z (centre data p ~ x p1(tau), odd harmonics on the half grid, near_null.harmonics). The step is
dz = (TO - FROM) / lam. Per bin of k (equal width in k): the largest state amplitude, the rms state amplitude, the largest dz
amplitude, the share of the step's squared amplitudes, and the step over the state amplitude. Also the lag-1 autocorrelation of
dz(p1) on the grid (-1 is a sign flip at every point) and of its smooth part (harmonics below 0.5 M kept). The selftest plants
a state decaying as exp(-k/40) and a step at a known band, and checks the bin shares to 1e-9 and the autocorrelation sign;
--mutate=bins shifts every harmonic by 40 orders and --mutate=lam doubles lam: each makes it fail (exit 1).
"""
import json
import os
import sys

import numpy as np

arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d  # noqa: E731
sys.path.insert(0, os.path.expanduser(arg("--hp", "~/Source/choptuik-1153-nh/hp")))
from near_null import harmonics  # noqa: E402


def p1_of(path):
    z = np.load(path, allow_pickle=True)
    M = int(json.loads(str(z["meta"]))["M"])
    return (np.asarray(z["zh"], dtype=float)[:M] + np.asarray(z["zl"], dtype=float)[:M]), M


def lag1(f):
    f = f - f.mean()
    return float(np.sum(f[1:] * f[:-1]) / np.sum(f * f))


def table(s, d, M, nb, lines):
    hs, hd = harmonics(s, 1), harmonics(d, 1)
    ks = sorted(hs)
    tot = sum(v * v for v in hd.values())
    lines.append("| k range | state max amp | state rms amp | step max amp | step share | step / state (rms) |")
    lines.append("|---|---|---|---|---|---|")
    shares = []
    for b in range(nb):
        lo, hi = b * M // nb, (b + 1) * M // nb
        kk = [k for k in ks if lo <= k < hi]
        a = np.array([hs[k] for k in kk]); c = np.array([hd[k] for k in kk])
        sh = float(np.sum(c * c) / tot); shares.append(sh)
        lines.append(f"| {lo}-{hi - 1} | {a.max():.3e} | {np.sqrt(np.mean(a * a)):.3e} | {c.max():.3e} | {sh:.4f} | {np.sqrt(np.mean(c * c)) / np.sqrt(np.mean(a * a)):.3e} |")
    return shares


def smooth(d, M, frac=0.5):
    th = np.pi * np.arange(M) / M
    out = np.zeros(M)
    for k in range(1, int(frac * M), 2):
        out += 2 / M * np.sum(d * np.cos(k * th)) * np.cos(k * th) + 2 / M * np.sum(d * np.sin(k * th)) * np.sin(k * th)
    return out


def selftest(mutate):
    M, nb = 320, 10
    th = np.pi * np.arange(M) / M
    ks = np.arange(1, M, 2)
    s = sum(np.exp(-k / 40) * np.cos(k * th) for k in ks)
    shift = 40 if mutate == "bins" else 0
    d = sum(np.cos((k + shift) * th) for k in (101, 103, 105)) + sum(0.5 * np.cos(k * th) for k in (301, 303))
    lam = 0.125
    d = d * (2 if mutate == "lam" else 1)
    lines = []
    sh = table(s, d, M, nb, lines)
    want = np.zeros(nb); want[3] = 3.0; want[9] = 0.5; want /= want.sum()
    ok = np.allclose(sh, want, atol=1e-6) and lag1(d) < 0.9 and abs(np.abs(d).max() - np.abs(sum(np.cos(k * th) for k in (101, 103, 105)) + sum(0.5 * np.cos(k * th) for k in (301, 303))).max()) < 1e-9
    print("selftest", "passed" if ok else "FAILED", f"(mutate {mutate or 'none'}); planted {np.round(want, 4)}, got {np.round(sh, 4)}")
    return 0 if ok else 1


def main():
    mutate = next((a.split("=")[1] for a in sys.argv if a.startswith("--mutate=")), "")
    if "--selftest" in sys.argv:
        return selftest(mutate)
    paths = [a for a in sys.argv[1:] if a.endswith(".npz")]
    lam = float(arg("--lam")); nb = int(arg("--bins", 10))
    s, M = p1_of(paths[0]); a, _ = p1_of(paths[1]); b, _ = p1_of(paths[2])
    d = (b - a) / lam
    lines = [f"# p1 by harmonic order: state {os.path.basename(paths[0])}, step {os.path.basename(paths[1])} -> {os.path.basename(paths[2])}, lam {lam}", ""]
    table(s, d, M, nb, lines)
    lines += ["", f"lag-1 autocorrelation of dz(p1) on the grid: {lag1(d):.4f}; of its part below 0.5 M: {lag1(smooth(d, M)):.4f}; |p1| max {np.abs(s).max():.1f}, |dz(p1)| max {np.abs(d).max():.4f}"]
    print("\n".join(lines))
    if arg("--out"):
        open(arg("--out") + ".md", "w").write("\n".join(lines) + "\n")


if __name__ == "__main__":
    sys.exit(main())
