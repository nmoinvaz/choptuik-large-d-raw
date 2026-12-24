#!/usr/bin/env python3
"""Whether the states of a march in the ties lie on one branch (#1326).

    python3 ladder_8up_branch.py START.npz DIR [--mutate=swap]

START is the state at x = 0 and DIR holds ladder_8up_retie.py's x<value>.npz. For each state: Delta, A = |harmonic 1 of p1|
sqrt(D - 2) and h3/h1. For each x from the fourth on: how far the state is from the quadratic in x through the three before it,
against how far it is from the state before, both in the weighted unknowns, and the same for Delta and h3/h1. Exit 1 where a
state is as far from the quadratic as a quarter of its distance from the state before. --mutate=swap moves the last state by
the change of the one before it and must fail.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mpmath as mp  # noqa: E402
import numpy as np  # noqa: E402

from form_s import scale_s  # noqa: E402
from octo_corrector import load_o  # noqa: E402

mp.mp.dps = 50


def main(argv):
    mutate = "--mutate=swap" in argv
    start, where = [a for a in argv if not a.startswith("--")]
    names = sorted((mp.mpf(n[1:-4]), os.path.join(where, n)) for n in os.listdir(where) if n.startswith("x") and n.endswith(".npz"))
    xs, states = [], []
    for x, path in [(mp.mpf(0), start)] + names:
        z, meta = load_o(path)
        xs.append(x)
        states.append([mp.fsum(mp.mpf(float(q[i])) for q in z) for i in range(len(z[0]))])
    M, K, D = int(meta["M"]), len(meta["nodes"]), float(meta["D_str"])
    zero = np.zeros(len(states[0]))
    w = scale_s(zero + 1.0, D, M, K) - scale_s(zero, D, M, K)
    th = np.pi * np.arange(M) / M
    if mutate:
        states[-1] = [a + (b - c) for a, b, c in zip(states[-1], states[-2], states[-3])]
    rows = []
    for x, z in zip(xs, states):
        p1 = np.array([float(v) for v in z[:M]])
        h = [abs(2 / M * complex(p1 @ np.cos(n * th), p1 @ np.sin(n * th))) for n in (1, 3)]
        rows.append((h[0] * np.sqrt(D - 2), h[1] / h[0]))
        print(f"x {mp.nstr(x, 8)}: Delta {mp.nstr(z[-1], 22)}, A {rows[-1][0]:.10f}, h3/h1 {rows[-1][1]:.10f}")
    far = lambda a, b: max(float(abs(u - v)) * s for u, v, s in zip(a, b, w))    # noqa: E731
    bad = 0
    for i in range(3, len(xs)):
        near = xs[i - 3:i]
        weights = [mp.fprod((xs[i] - b) / (a - b) for b in near if b != a) for a in near]
        guess = [mp.fsum(c * states[i - 3 + j][k] for j, c in enumerate(weights)) for k in range(len(zero))]
        off, moved = far(states[i], guess), far(states[i], states[i - 1])
        ok = off <= 0.25 * moved
        bad += not ok
        print(f"x {mp.nstr(xs[i], 8)}: {off:.2e} from the quadratic through the three before, {moved:.2e} from the one before; Delta off "
              f"{mp.nstr(abs(states[i][-1] - guess[-1]), 3)}: {'ok' if ok else 'FAIL'}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
