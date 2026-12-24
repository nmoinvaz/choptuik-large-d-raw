#!/usr/bin/env python3
"""ladder_reduce.py with a longer held approach (#1326). Same arguments.

    python3 ladder_8up_solve.py START.npz OUT.npz --D=74 ... (ladder_reduce.py's options)

ladder_reduce.py's held approach ends once a full step is at most 1e-8, whatever |F| is. A start that stops at |F| 1e-7 has
weak directions with gains near 1e13 in place of 1e24, and the solve fails. Here the approach is called again from where it
ended, until |F| <= 1e-9 or 40 more calls. Nothing else is changed, and ladder_reduce.py is not edited.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ladder_reduce  # noqa: E402

FLOOR, CALLS = 1e-9, 40
_approach = ladder_reduce.approach


def approach(c, z, h, k, near, qd, it_max=60):
    z, nF, ok = _approach(c, z, h, k, near, qd, it_max)
    for i in range(CALLS):
        if not ok or nF <= FLOOR:
            break
        print(f"    held again {i + 1}: |F| {nF:.1e} above {FLOOR:.0e}", flush=True)
        z, nF, ok = _approach(c, z, h, k, near, qd, it_max)
    return z, nF, ok


if __name__ == "__main__":
    ladder_reduce.approach = approach
    ladder_reduce.mp.mp.dps = 60
    sys.exit(ladder_reduce.main(sys.argv[1:]))
