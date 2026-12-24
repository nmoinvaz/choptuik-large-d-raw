#!/usr/bin/env python3
"""ladder_reduce.py --ratios' table for one solution at every integer D of a walk (#1326).

    python3 ladder_8up_ratios.py OUT.json --states=DIR --n=8 --base=3,4,5,6 --at=46,50,63,68 --top=3,4,5,6,7 --top_D=68 --D=45:70

DIR holds N_D<D>.npz, the state of solution N at D. ladder_start.index predicts the ratios of solution --n from the solutions
--base at each D of --at, and from --top at --top_D. The table is the --base prediction as a polynomial in 1/(D - 2) through
the --at points, plus the difference of the two predictions at --top_D: the solutions of --top that are missing elsewhere.
ladder_reduce.py reads the table at the exact string of each D, so every D of the walk needs its own entry.
"""
import contextlib
import io
import json
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402

from ladder_start import index, weights  # noqa: E402


def predict(folder, ns, D, n, tmp):
    """{harmonic: complex} of solution n at D from the solutions ns"""
    states = ",".join(f"{k}:{os.path.join(folder, f'{k}_D{D}.npz')}" for k in ns)
    table = os.path.join(tmp, f"q_{D}_{len(ns)}.json")
    with contextlib.redirect_stdout(io.StringIO()) as said:
        try:
            index(os.path.join(tmp, "guess.npz"), table, dict(states=states, n=str(n)))
        except SystemExit as e:  # its misfit stop, after the table is written
            print(f"  {e}")
    print(f"D {D} from {ns}:\n{said.getvalue().rstrip()}")
    q = json.load(open(table))
    (q,) = q.values()
    return {int(j): complex(*v) for j, v in q.items()}


def main(argv):
    o = dict(a[2:].split("=", 1) for a in argv if a.startswith("--"))
    out = next(a for a in argv if not a.startswith("--"))
    ints = lambda s: [int(v) for v in s.split(",")]                                    # noqa: E731
    lo, hi = (int(v) for v in o["D"].split(":"))
    base, top, at, n = ints(o["base"]), ints(o["top"]), ints(o["at"]), int(o["n"])
    with tempfile.TemporaryDirectory() as tmp:
        q = {D: predict(o["states"], base, D, n, tmp) for D in at}
        shift = predict(o["states"], top, int(o["top_D"]), n, tmp)
        own = q.get(int(o["top_D"])) or predict(o["states"], base, int(o["top_D"]), n, tmp)
    xs, table = [1 / (D - 2) for D in at], {}
    for D in range(lo, hi + 1):
        w = weights(xs, 1 / (D - 2))
        v = {j: sum(a * q[d][j] for a, d in zip(w, at)) + shift[j] - own[j] for j in shift}
        table[str(D)] = {str(j): [float(z.real), float(z.imag)] for j, z in v.items()}
    json.dump(table, open(out, "w"))
    for j in (7, 9, 11, 13):
        print(f"harmonic {j}: ratio's size at D {lo} {abs(complex(*table[str(lo)][str(j)])):.4f}, at D {hi} "
              f"{abs(complex(*table[str(hi)][str(j)])):.4f}; --top's shift {abs(shift[j] - own[j]):.4f}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
