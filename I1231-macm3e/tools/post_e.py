#!/usr/bin/env python3
"""Print the #1231 post body for one lift of I1231-macm3e; every number computed from the files (needs numpy: run with a venv python).
post_e.py NAME D M_TOP START_FILE TABLE_ERR NODES_TEXT FAIL_TAILS_JSONL   (wall and RSS read from logs/NAME.exit)"""
import json, sys
import numpy as np
from fractions import Fraction as Fr
name, D, Mt, start, err, nodes, ft = sys.argv[1:8]
z = np.load(f"inputs/{start}", allow_pickle=True)
m0 = json.loads(str(z["meta"]))
d0 = Fr(float(z["zh"][-1])) + Fr(float(z["zl"][-1]))
x = [json.loads(l) for l in open(f"out/lift_{name}.jsonl") if l.strip()][-1]
d = Fr(x["Delta"]) + Fr(x["Delta_lo"])
f = json.loads(open(ft).readline())
e = dict((l.split(None, 1) + [""])[:2] for l in open(f"logs/{name}.exit").read().strip().splitlines())
step = float(d - d0)
print(f"D {D} M {Mt} from the converged M {m0['M']} state ({nodes}; ks {x['ks']}, kc {x.get('kcs', x.get('kc'))}): Delta {x['Delta']!r} + {x['Delta_lo']:.6e}, |F| {x['F']:.2e}, "
      f"tail_h {x['tail_h']:.1e}, tail_c {x['tail_c']:.1e}, ratio_h {('%.3f' % f['ratio_h']) if (f['ratio_h'] == f['ratio_h'] and f['tail_h'] != 0) else 'undefined (tail_h prints 0: below double range or exactly zero, not distinguished)'} (last node), wall {e['wall'].strip()} s, peak RSS {e['peak_gb'].strip()} GB.")
print(f"Delta({Mt}) - Delta({m0['M']}) = {step:+.3e} (hi+lo exact; Delta({m0['M']}) = {float(d0)!r} + {float(d0 - Fr(float(d0))):.6e}); table err {err} -> |step|/err {abs(step)/float(err):.2g}. "
      "The table err and the step are estimators of the M-neighbour change, not bounds.")
