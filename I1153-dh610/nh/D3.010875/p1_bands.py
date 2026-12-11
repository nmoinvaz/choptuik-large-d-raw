#!/usr/bin/env python3
"""#1153: the p1 harmonics of stored states: the largest |harmonic| of p1 in bands of k / M, and its decade profile.

    python3 p1_bands.py STATE.npz [STATE.npz ...] [--hp DIR] [--out FILE.md]
    python3 p1_bands.py --selftest [--mutate=band|field]

p1 is the first M entries of z (odd harmonics on the half grid, near_null.harmonics). Bands of k / M: [0,.5), [.5,.8),
[.8,.9), [.9,.95), [.95,1]. The selftest plants 1e-3 at k 41, 83, 105, 119, 125 (M 128) and checks each planted
amplitude lands in its band to 1e-3 relative (the 1e-15 plant sits 1e-12 below the largest); --mutate=band moves the 0.9 edge to 0.8 and --mutate=field reads c0's block
instead of p1: each makes it fail (exit 1).
"""
import json, os, sys
import numpy as np

arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d  # noqa: E731
sys.path.insert(0, os.path.expanduser(arg("--hp", "~/Source/choptuik-1153-nh/hp")))
from near_null import harmonics  # noqa: E402

EDGES = [0.0, 0.5, 0.8, 0.9, 0.95, 1.0001]
LAB = ["0-.5", ".5-.8", ".8-.9", ".9-.95", ".95-1"]


def bands(z, M, edges=EDGES, start=0):
    h = harmonics(np.asarray(z[start:start + M], dtype=float), 1)
    mx = [0.0] * (len(edges) - 1)
    at = [0] * (len(edges) - 1)
    for k, v in h.items():
        for b in range(len(mx)):
            if edges[b] <= k / M < edges[b + 1] and v > mx[b]:
                mx[b], at[b] = v, k
    return mx, at, h


def selftest(mutate):
    M = 128
    th = np.pi * np.arange(M) / M
    plant = {41: 1e-3, 83: 1e-6, 105: 1e-9, 119: 1e-12, 125: 1e-15}   # k/M .32 .65 .82 .93 .98
    p1 = sum(a * np.cos(k * th) for k, a in plant.items())
    z = np.concatenate([p1, np.zeros(M)])
    edges = list(EDGES)
    if mutate == "band":
        edges[3] = 0.8
    mx, at, _ = bands(z, M, edges, start=M if mutate == "field" else 0)
    want = [1e-3, 1e-6, 1e-9, 1e-12, 1e-15]
    ok = all(abs(m - w) <= 1e-3 * w for m, w in zip(mx, want))
    print("selftest", "passed" if ok else "FAILED", f"(mutate {mutate or 'none'}); got {['%.1e' % m for m in mx]}")
    return 0 if ok else 1


def main():
    mutate = next((a.split("=")[1] for a in sys.argv if a.startswith("--mutate=")), "")
    if "--selftest" in sys.argv:
        return selftest(mutate)
    lines = ["| state | M | " + " | ".join(f"max p1, k/M {l}" for l in LAB) + " | k of the largest at .8-.9 | k of the largest in .9-1 |", "|---|---|" + "---|" * 7]
    prof = []
    skip = {sys.argv[i + 1] for i, a in enumerate(sys.argv) if a in ("--hp", "--out")}
    for p in [a for a in sys.argv[1:] if a.endswith(".npz") and a not in skip]:
        z = np.load(p, allow_pickle=True)
        M = int(json.loads(str(z["meta"]))["M"])
        mx, at, h = bands(np.asarray(z["zh"], dtype=float) + np.asarray(z["zl"], dtype=float), M)
        top = max((v, k) for k, v in h.items() if k / M >= 0.9)
        lines.append(f"| {os.path.basename(p)} | {M} | " + " | ".join(f"{m:.2e}" for m in mx) + f" | {at[2]} | {top[1]} |")
        ks = sorted(h)
        prof.append(f"{os.path.basename(p)}: " + ", ".join(f"k {k}: {h[k]:.1e}" for k in ks[::max(1, len(ks) // 16)]))
    out = "\n".join(lines + [""] + prof)
    print(out)
    if arg("--out"):
        open(arg("--out"), "w").write(out + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
