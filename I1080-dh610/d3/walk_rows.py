#!/usr/bin/env python3
"""#1080 walk d: the rows of the control walk in order, one file: d2's row 0 (it 0), then each d3 row (k1, k2, ...) with `it`
renumbered 1, 2, ... (every walk row.jsonl holds one row with it 0).

    python3 walk_rows.py D2_ROWS.jsonl D3_DIR OUT.jsonl
"""
import glob
import json
import os
import re
import sys

d2, d3, out = sys.argv[1:4]
rows = [json.loads(open(d2).readline())]
ks = sorted(glob.glob(os.path.join(d3, "k*", "row.jsonl")), key=lambda p: int(re.search(r"k(\d+)", p).group(1)))
for p in ks:
    rows.append(json.loads(open(p).readline()))
with open(out, "w") as fh:
    for i, r in enumerate(rows):
        fh.write(json.dumps(dict(r, it=i)) + "\n")
print(f"{out}: {len(rows)} rows (d2 row 0 + {len(ks)} d3 rows)")
