#!/usr/bin/env python3
"""#1153 m317 march: march_rn.py with the tolerance of every pilot.py call (the solve and the replan) set to 1e-20.

    python3 -I drive_m317.py OUT Z1 Z2 Z3 D [march_rn.py options]
march_rn.py's one-D ladder solves its last D to the pilot default 1e-28; t5's order of 9 Dec 2026 asks for 1e-20. The wrapper
appends --tol 1e-20 to pilot.py commands that carry no --tol, and changes nothing else (march_rn.py and pilot.py are untouched).
"""
import os
import sys

HP = os.path.expanduser("~/Source/choptuik-1153-renode/hp")
sys.path.insert(0, HP)
sys.path.insert(0, os.path.join(HP, "i1153"))
import chain_q  # noqa: E402
import march_rn  # noqa: E402

_run = chain_q.run


def run(cmd, dry):
    if len(cmd) > 1 and os.path.basename(cmd[1]) == "pilot.py" and "--tol" not in cmd:
        cmd = cmd + ["--tol", "1e-20"]
    return _run(cmd, dry)


chain_q.run = run
sys.argv[0] = os.path.join(HP, "i1153", "march_rn.py")
sys.exit(march_rn.main())
