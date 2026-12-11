#!/usr/bin/env python3
"""#1153 cont384: where the residual of a start state sits, by block (no solve, one residual).

    python3 blockF.py STATE.npz [STATE.npz ...] [--threads 4] [--hp DIR] [--out FILE.md]
    python3 blockF.py --selftest [--mutate=blocks|phase]

Blocks 0..K of 4M rows each (block 0 the centre series, block K+1 - 1 the horizon block, as kf_step.block_ratios) and the phase row
(the last, which fixes Delta's gauge). Per block max|F|, the 2-norm and the share of |F|_2^2; the largest block by max|F|.
The selftest plants a residual with a known spike in one block and in the phase row and checks each to 1e-12; --mutate=blocks shifts
the block edges by 4M rows and --mutate=phase reads the last block's last row as the phase row: each makes it exit 1.
"""
import os
import sys

import numpy as np

arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d  # noqa: E731
HP = os.path.expanduser(arg("--hp", "~/Source/choptuik-1153-nh/hp"))
sys.path.insert(0, HP)
sys.path.insert(0, os.path.join(HP, "i1153"))


def by_block(F, M, K, mutate=""):
    """[(block, max|F|, |F|_2, share of |F|_2^2)] for blocks 0..K and the phase row (block K + 1)"""
    sh = 4 * M if mutate == "blocks" else 0
    rows = []
    tot = float(np.sum(F * F))
    for b in range(K + 1):
        r = F[b * 4 * M + sh:(b + 1) * 4 * M + sh]
        rows.append((b, float(np.abs(r).max()), float(np.linalg.norm(r)), float(np.sum(r * r)) / tot))
    p = F[-2] if mutate == "phase" else F[-1]
    rows.append((K + 1, abs(float(p)), abs(float(p)), float(p * p) / tot))
    return rows


def selftest(mutate):
    M, K = 16, 5
    F = np.full(4 * M * (K + 1) + 1, 1e-9)
    F[3 * 4 * M + 7] = 2e-3
    F[-1] = 5e-4
    rows = by_block(F, M, K, mutate)
    big = max(rows[:-1], key=lambda r: r[1])
    ok = big[0] == 3 and abs(big[1] - 2e-3) < 1e-12 and abs(rows[-1][1] - 5e-4) < 1e-12
    print("selftest", "passed" if ok else "FAILED", f"(mutate {mutate or 'none'}): largest block {big[0]} {big[1]:.3e}, phase {rows[-1][1]:.3e}")
    return 0 if ok else 1


def main():
    mutate = next((a.split("=")[1] for a in sys.argv if a.startswith("--mutate=")), "")
    if "--selftest" in sys.argv:
        return selftest(mutate)
    import pilot
    from hpkernel.driver import load
    paths = [a for a in sys.argv[1:] if a.endswith(".npz")]
    threads = int(arg("--threads", 4))
    lines = []
    for p in paths:
        zh, zl, meta, segs_t, iv = pilot.start_state(*load(p))
        M = int(meta["M"])
        A, kappa = float(meta.get("A", 1.45e-3)), float(meta.get("kappa", 5.5))
        ch = pilot.Chart(zh, zl, meta, threads, A, kappa, 0, 1e-30, 0.05, segs_t, iv, lambda m: None)
        K = (len(zh) - 1) // (4 * M) - 1
        Fh, Fl = (np.asarray(x) for x in ch.s.residual(zh, zl))
        F = Fh + Fl
        rows = by_block(F, M, K)
        big = sorted(rows, key=lambda r: -r[1])[:4]
        lines.append(f"## {os.path.basename(p)}: M {M}, max|F| {np.abs(F).max():.4e}, |F|_2 {np.linalg.norm(F):.4e}")
        lines.append("")
        lines.append("| block | max|F| | |F|_2 | share of |F|_2^2 |")
        lines.append("|---|---|---|---|")
        for b, mx, n2, sh in big:
            lines.append(f"| {'phase' if b == K + 1 else b} | {mx:.3e} | {n2:.3e} | {sh:.4f} |")
        lines.append("")
        print("\n".join(lines[-8:]), flush=True)
    if arg("--out"):
        open(arg("--out"), "w").write("\n".join(lines) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
