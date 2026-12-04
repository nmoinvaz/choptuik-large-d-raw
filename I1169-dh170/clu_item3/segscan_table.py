"""Table of the plan-end scan: DIR holds seg_<node>_<idx>_<0|p1|-1>.json from run_segscan.sh, one point each (lambda
1.0877727272727267+4.79811235253509i, D 30.0688 M64). One row per run: the moved end and its move, the arg det head in hex,
its difference from the stored value, and whether it equals the stored value in bits.

    python3 -I segscan_table.py DIR
Exits 1 if any run's arg det equals the stored one (a one-ulp plan end then reproduces it)."""
import glob
import json
import os
import re
import sys

d = sys.argv[1]
rows = []
for f in glob.glob(os.path.join(d, "seg_*.json")):
    m = re.match(r"seg_(\d+)_(\d+)_(0|p1|-1)\.json$", os.path.basename(f))
    node, idx, mv = int(m[1]), int(m[2]), {"0": "none", "p1": "+1 ulp", "-1": "-1 ulp"}[m[3]]
    r = json.load(open(f))["rows"][0]
    rows.append((mv != "none", node, idx, {"+1 ulp": 1, "-1 ulp": 2}.get(mv, 0), mv, r["head"][1], r["stored"][1], r["d_arg"],
                 r["equal"][1], r["equal"]))
rows.sort()
print("| end | move | arg det | stored | d arg | arg det equals the stored | other three floats equal |")
print("|---|---|---|---|---|---|---|")
for _, node, idx, _, mv, h, s, da, eq, alleq in rows:
    print(f"| {node}:{idx} | {mv} | `{h}` | `{s}` | {da:+.3e} | {'yes' if eq else 'no'} | {'yes' if all(alleq[i] for i in (0, 2, 3)) else 'no'} |")
hits = [r for r in rows if r[8]]
print(f"\n{len(rows)} runs, {len(hits)} with arg det equal to the stored one")
sys.exit(1 if hits else 0)
