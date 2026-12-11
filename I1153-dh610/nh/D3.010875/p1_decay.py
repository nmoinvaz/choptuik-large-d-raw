#!/usr/bin/env python3
"""#1153: p1's harmonic amplitudes per bin of k and a decay length, for converged or start states (no solve).

    python3 -I p1_decay.py STATE.npz [STATE.npz ...] [--bins 10] [--hp DIR] [--out FILE.md]
    python3 -I p1_decay.py --selftest [--mutate=length|bins]

p1 is the first block of z (odd harmonics on the half grid, near_null.harmonics). Per bin of k (equal width): the largest and the
rms amplitude. The decay length L is the least-squares slope of ln(amplitude) against k over the harmonics with k between 0.25 M
and 0.95 M, A ~ exp(-k / L), by lstsq on the harmonics' logs (the smallest-amplitude harmonics near zero are not dropped: a
harmonic below 1e-300 is floored). The selftest plants exp(-k/45) and checks L to 1%; --mutate=length plants 60, --mutate=bins
moves the fit window to 0.5-1 M (planted noise floor): each makes it fail (exit 1).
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
    return np.asarray(z["zh"], dtype=float)[:M] + np.asarray(z["zl"], dtype=float)[:M], M


def decay(h, M, lo=0.25, hi=0.95):
    ks = np.array([k for k in sorted(h) if lo * M <= k <= hi * M], dtype=float)
    y = np.log(np.maximum([h[int(k)] for k in ks], 1e-300))
    slope = np.polyfit(ks, y, 1)[0]
    return -1 / slope


def bins(h, M, nb):
    out = []
    for b in range(nb):
        a = np.array([v for k, v in h.items() if b * M // nb <= k < (b + 1) * M // nb])
        out.append((a.max(), np.sqrt(np.mean(a * a))))
    return out


def selftest(mutate):
    M = 320
    th = np.pi * np.arange(M) / M
    L = 60 if mutate == "length" else 45
    f = sum(np.exp(-k / L) * np.cos(k * th) for k in range(1, M, 2))
    h = harmonics(f, 1)
    if mutate == "bins":
        h = {k: (v if k < 0.5 * M else 1e-3) for k, v in h.items()}
    got = decay(h, M)
    ok = abs(got - 45) < 0.45
    print("selftest", "passed" if ok else "FAILED", f"(mutate {mutate or 'none'}); planted L 45, got {got:.2f}")
    return 0 if ok else 1


def main():
    mutate = next((a.split("=")[1] for a in sys.argv if a.startswith("--mutate=")), "")
    if "--selftest" in sys.argv:
        return selftest(mutate)
    nb = int(arg("--bins", 10))
    paths = [a for a in sys.argv[1:] if a.endswith(".npz")]
    rows, lines = [], ["# p1 amplitudes per bin of k (max / rms) and the decay length L (A ~ exp(-k/L), k in 0.25-0.95 M)", ""]
    for p in paths:
        s, M = p1_of(p)
        h = harmonics(s, 1)
        rows.append((os.path.basename(p), bins(h, M, nb), decay(h, M), float(np.abs(s).max())))
    edges = [f"{b * M // nb}-{(b + 1) * M // nb - 1}" for b in range(nb)]
    lines.append("| state | L | max p1 | " + " | ".join(edges) + " |")
    lines.append("|---|---|---|" + "---|" * nb)
    for n, bb, L, mx in rows:
        lines.append(f"| {n} | {L:.2f} | {mx:.1f} | " + " | ".join(f"{m:.2e}/{r:.2e}" for m, r in bb) + " |")
    print("\n".join(lines))
    if arg("--out"):
        open(arg("--out"), "w").write("\n".join(lines) + "\n")


if __name__ == "__main__":
    sys.exit(main())
