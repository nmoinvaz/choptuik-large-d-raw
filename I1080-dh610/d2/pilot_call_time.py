#!/usr/bin/env python3
"""#1080 pilot: the time of one inner residual call (34 digits, order 40) at walk d2's row-0 point against the point
iteration 1 solves at, both from row 0's solved harmonics, and the residual max|r_3..r_5| each starts with.

    python3 pilot_call_time.py WALK.jsonl           (run from solver/inner_stokes of the walk's worktree)
"""
import json
import os
import sys
import time

import mpmath as mp

sys.path.insert(0, os.getcwd())             # the walk worktree's solver/inner_stokes
import inner_mp as IM  # noqa: E402

rows = [json.loads(line) for line in open(sys.argv[1]) if line.strip()]
r0 = rows[0]
M, r1, dps, p, margin = 5, "0.17", 34, 40, 12
mp.mp.dps = dps
v = [mp.mpf(x) for x in r0["F3"]]
pts = [("row 0 point", mp.mpf(repr(r0["A"])), mp.mpf(repr(r0["wf"]))),
       ("iteration 1 point", mp.mpf(repr(r0["A"])) + mp.mpf(repr(r0["dA"])), mp.mpf(repr(r0["wf"])) + mp.mpf(repr(r0["dwf"])))]
for name, A, wf in pts:
    t0 = time.time()
    r, info = IM.residual_demixed([A, wf] + list(v), M, r1, p=p, margin=margin)
    sec = time.time() - t0
    print(f"{name}: A {mp.nstr(A, 17)} wf {mp.nstr(wf, 17)}  one call {sec:.1f} s  max|r_3..r_5| {mp.nstr(max(abs(x) for x in r[2:]), 4)}  "
          f"|R_1| {mp.nstr(mp.sqrt(r[0] ** 2 + r[1] ** 2), 4)}  steps {info['steps']}  ymax {mp.nstr(info['ymax'], 4)}", flush=True)
