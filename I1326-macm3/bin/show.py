"""one line per m7_wind tune record: status, evals, r1, H step, the tuned |F3/F1|, |F5/F3|, |F7/F5|, and the move of
the tuned harmonics from the start. usage: show.py rec.json ..."""
import json
import sys
from math import hypot

for f in sys.argv[1:]:
    d = json.load(open(f))
    p = [float(x) for x in d.get("p_tuned", d["p_final"])]
    p0 = [float(x) for x in d["p_start"]]
    F = [p[0]] + [hypot(p[k], p[k + 1]) for k in range(2, len(p), 2)]
    print(f"{f.split('/')[-1]}: A {d['A'][:9]} w {d['w'][:9]} {d['status']} evals {d['evals']} r1 "
          f"{float(d['r1'][0]):+.4e} {float(d['r1'][1]):+.4e} H {d['H_step']:.1e} ratios "
          + " ".join(f"{F[k + 1] / F[k]:.4f}" for k in range(len(F) - 1))
          + f" move {max(abs(a - b) for a, b in zip(p, p0)):.1e}")
