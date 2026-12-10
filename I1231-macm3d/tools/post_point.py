#!/usr/bin/env python3
"""Print the #1231 post body for one converged point, every number computed from the files. post_point.py D M OUTJSONL M_LOWER_RECORD_JSONL TABLE_ERR"""
import json, sys
from fractions import Fraction as Fr
D, M, out, low, err = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]
def last(path, m):
    r = [json.loads(l) for l in open(path) if l.strip()]
    r = [x for x in r if x["M"] == m and x.get("converged")]
    return r[-1]
a, b = last(out, M), last(low, int(sys.argv[6]))
step = (Fr(a["Delta"]) + Fr(a["Delta_lo"])) - (Fr(b["Delta"]) + Fr(b["Delta_lo"]))
print(f"D {D} M {M}: Delta {a['Delta']!r} + {a['Delta_lo']:.6e}, |F| {a['F']:.2e}, ks {a['ks']}, calls {a['its']}, wall {sum(sum(t) for t in a['t_its']):.0f} s of Newton calls, peak RSS {a['peak_rss_mb']/1024:.2f} GB, tail_h {a['tail_h']:.1e}, tail_c {a['tail_c']:.1e}")
print(f"Delta({M}) - Delta({sys.argv[6]}) = {float(step):+.3e} (hi+lo exact); table err {err} -> step/err {abs(float(step))/float(err):.1e}")
