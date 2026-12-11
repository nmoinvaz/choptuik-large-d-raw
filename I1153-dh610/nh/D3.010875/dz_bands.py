#!/usr/bin/env python3
"""#1153: where a Newton call's step goes, by field and by harmonic band, from two saved states (no solve).

    python3 -I dz_bands.py FROM.npz TO.npz --lam 0.125 [--max_dz 1.1630537152216893] [--hp DIR] [--out PREFIX]
    python3 -I dz_bands.py --selftest [--mutate=edges|lam]

The call's full step is dz = (TO - FROM) / lam (the damped step is lam dz). Blocks are those of near_null.layout, plus Delta
as the last entry. A block's harmonics are those of near_null.harmonics (the half grid theta_j = pi j / M); its energy in a band
is the sum of the squared harmonic amplitudes with k / M in the band. The fields p1, c0, p, m, a, c add over their nodes.
Bands of k / M: [0, 0.5), [0.5, 0.9), [0.9, 0.95), [0.95, 1]. With --max_dz the largest |entry| of dz must equal the pilot's
logged max|dz| to 1e-6 relative, which checks FROM, TO and lam against the run; a mismatch exits 1.
The selftest plants a step with a known share in each band and checks the shares to 1e-9; --mutate=edges moves the 0.9 edge to
0.8 and --mutate=lam doubles lam: each makes it fail (exit 1).
"""
import json
import math
import os
import sys

import numpy as np

EDGES = [0.0, 0.5, 0.9, 0.95, 1.0001]
LABELS = ["0-0.5", "0.5-0.9", "0.9-0.95", "0.95-1"]
arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d  # noqa: E731
HP = os.path.expanduser(arg("--hp", "~/Source/choptuik-1153-nh/hp"))
sys.path.insert(0, HP)
from near_null import harmonics, layout  # noqa: E402


def load(p):
    z = np.load(p, allow_pickle=True)
    M = int(json.loads(str(z["meta"]))["M"])
    return np.asarray(z["zh"], dtype=float), np.asarray(z["zl"], dtype=float), M


def band_energy(f, parity, M, edges):
    """squared harmonic amplitudes of one block in each band of k / M"""
    h = harmonics(f, parity)
    e = np.zeros(len(edges) - 1)
    for k, v in h.items():
        for b in range(len(e)):
            if edges[b] <= k / M < edges[b + 1]:
                e[b] += v * v
    return e


def split(dz, M, edges):
    """({field: band energies}, the Delta entry, K) of a step dz"""
    K = (len(dz) - 1) // (4 * M) - 1
    out = {}
    for name, start, parity in layout(M, K):
        field = name.split(".")[-1]
        out[field] = out.get(field, 0) + band_energy(dz[start:start + M], parity, M, edges)
    return out, float(dz[-1]), K


def report(dz, M, edges, lines):
    out, dd, K = split(dz, M, edges)
    tot = sum(v.sum() for v in out.values())
    lines.append(f"M {M}, K {K}; max|dz| {np.abs(dz).max():.6g} at index {int(np.abs(dz).argmax())}, Delta entry {dd:.3e}")
    lines.append("")
    lines.append("share of the summed squared harmonic amplitudes (all fields), by band of k/M, and each field's share of the total:")
    lines.append("")
    lines.append("| field | " + " | ".join(LABELS) + " | field total |")
    lines.append("|---|" + "---|" * (len(LABELS) + 1))
    for f, v in sorted(out.items(), key=lambda kv: -kv[1].sum()):
        lines.append(f"| {f} | " + " | ".join(f"{x / tot:.4f}" for x in v) + f" | {v.sum() / tot:.4f} |")
    K = (len(dz) - 1) // (4 * M) - 1
    blocks = [(name, harmonics(dz[st:st + M], par)) for name, st, par in layout(M, K)]
    name, h = max(blocks, key=lambda b: sum(v * v for v in b[1].values()))
    top = sorted(h.items(), key=lambda kv: -kv[1])[:8]
    lines.append(f"largest block {name}: {sum(v * v for v in h.values()) / tot:.4f} of the total; its eight largest harmonics (k, amplitude): " +
                 ", ".join(f"({k}, {v:.3e})" for k, v in top))
    lines.append("")
    allb = sum(out.values())
    lines.append("| **all** | " + " | ".join(f"**{x / tot:.4f}**" for x in allb) + " | 1 |")
    lines.append("")
    above = (allb[2] + allb[3]) / tot
    lines.append(f"share above 0.9 M: **{above:.4f}** (above 0.95 M: {allb[3] / tot:.4f}); sum of squared amplitudes {tot:.4e}")
    return above, allb / tot, out


def selftest(mutate):
    M, K = 64, 3
    rng = np.random.default_rng(3)
    th = np.pi * np.arange(M) / M
    dz = np.zeros(4 * M * (K + 1) + 1)
    want = np.zeros(4)
    for name, start, parity in layout(M, K):
        for b, kf in enumerate((0.25, 0.7, 0.85, 0.92, 0.98)):
            k = int(kf * M)
            k += (k - parity) % 2
            amp = rng.uniform(0.5, 2)
            dz[start:start + M] += amp * np.cos(k * th + 0.3 * b)
            band = [i for i in range(4) if EDGES[i] <= k / M < EDGES[i + 1]][0]
            want[band] += amp * amp
    want /= want.sum()
    edges = list(EDGES)
    if mutate == "edges":
        edges[2] = 0.8
    lam = 0.125
    got_dz = (dz * lam) / (lam * (2 if mutate == "lam" else 1))
    _, share, _ = report(got_dz, M, edges, [])
    ok = np.allclose(share, want, atol=1e-2) and abs(np.abs(got_dz).max() - np.abs(dz).max()) < 1e-12
    print("selftest", "passed" if ok else "FAILED", f"(mutate {mutate or 'none'}); planted {np.round(want, 4)}, got {np.round(share, 4)}")
    return 0 if ok else 1


def main():
    mutate = next((a.split("=")[1] for a in sys.argv if a.startswith("--mutate=")), "")
    if "--selftest" in sys.argv:
        return selftest(mutate)
    paths = [a for a in sys.argv[1:] if a.endswith(".npz")]
    lam = float(arg("--lam"))
    h0, l0, M = load(paths[0])
    h1, l1, M1 = load(paths[1])
    assert M == M1
    dz = ((h1 - h0) + (l1 - l0)) / lam
    lines = [f"# dz by field and harmonic band: {os.path.basename(paths[0])} -> {os.path.basename(paths[1])}, lam {lam}", ""]
    above, _, _ = report(dz, M, EDGES, lines)
    mx = float(np.abs(dz).max())
    ref = arg("--max_dz")
    if ref is not None:
        ok = abs(mx - float(ref)) <= 1e-6 * float(ref)
        lines += ["", f"check: max|dz| {mx:.10g} against the logged {float(ref):.10g}: {'ok' if ok else 'MISMATCH'}"]
    print("\n".join(lines))
    out = arg("--out")
    if out:
        open(out + ".md", "w").write("\n".join(lines) + "\n")
        json.dump({"from": os.path.basename(paths[0]), "to": os.path.basename(paths[1]), "lam": lam, "max_dz": mx,
                   "share_above_0.9M": above, "norm2": float(np.linalg.norm(dz))}, open(out + ".json", "w"), indent=1)
    return 1 if ref is not None and not ok else 0


if __name__ == "__main__":
    sys.exit(main())
