#!/usr/bin/env python3
"""Print the #1231 post body for one node-0.9 M 192 lift; every number computed from the files (needs numpy: run with a venv python).
post_node9.py D TABLE_ERR WALL_S PEAK_GB FAIL_TAILS_JSONL"""
import json, sys
import numpy as np
from fractions import Fraction as Fr
D, err, wall, gb, ft = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]
Df = f"{float(D):.4f}"
z = np.load(f"inputs/lift1231_D{Df}_M160.npz", allow_pickle=True)
d160 = Fr(float(z["zh"][-1])) + Fr(float(z["zl"][-1]))
x = [json.loads(l) for l in open(f"out/lift_D{D}_n9_ks600_points.jsonl") if l.strip()][-1]
d = Fr(x["Delta"]) + Fr(x["Delta_lo"])
f = json.loads(open(ft).readline())
step = float(d - d160)
print(f"D {D} M 192 (node 0.9 added to the 13 nodes of the M 160 state, ks {x['ks']}, f64 Jacobian): Delta {x['Delta']!r} + {x['Delta_lo']:.6e}, |F| {x['F']:.2e}, "
      f"tail_h {x['tail_h']:.1e}, tail_c {x['tail_c']:.1e}, ratio_h {f['ratio_h']:.3f} (last node 0.9), wall {wall} s, peak RSS {gb} GB.")
print(f"Delta(192) - Delta(160) = {step:+.3e} (hi+lo exact, Delta(160) = {float(d160)!r} + {float(d160 - Fr(float(d160))):.6e}); table err {err} (dM neighbours) -> |step|/err {abs(step)/float(err):.1e}. "
      "Both are estimators of the M-neighbour change, not bounds.")
