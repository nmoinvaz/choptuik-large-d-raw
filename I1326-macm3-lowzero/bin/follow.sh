#!/bin/bash
# usage: follow.sh A0 A1 A2 ...: line.sh at A2, A3, ... with w extrapolated from the two points before; A0, A1 already done
. "$HOME/Source/out-1326x3/bin/env.sh"
pa=$1 a=$2
shift 2
for n in "$@"; do
  w=$(python3 -I - "$OUT/line/A${pa}_c.json" "$OUT/line/A${a}_c.json" "$n" <<'PY'
import json, sys
p, q = (json.load(open(f)) for f in sys.argv[1:3])
x0, x1, y0, y1 = float(p["A"]), float(q["A"]), float(p["w"]), float(q["w"])
print(f"{y1 + (y1 - y0) / (x1 - x0) * (float(sys.argv[3]) - x1):.9f}")
PY
  )
  "$OUT/bin/line.sh" "$n" "$w" "$OUT/line/A${a}_c.json"
  [ -f "$OUT/line/A${n}_c.json" ] || { echo "no value at A $n"; exit 1; }
  pa=$a a=$n
done
