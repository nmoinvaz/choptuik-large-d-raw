#!/bin/bash
# usage: column.sh A...: M = 5 tunes from the line point at A down to w = 0.452467316 and up to 0.552467316,
# in steps of at most 0.026, into edge/A<A>_<w>.json
. "$HOME/Source/out-1326x3/bin/env.sh"
for A in "$@"; do
  c="$OUT/line/A${A}_c.json"
  [ -f "$c" ] || { echo "no line point at A $A"; continue; }
  for end in 0.452467316 0.552467316; do
    prev=$c
    for w in $(python3 -I -c "
import json, math
w0 = float(json.load(open('$c'))['w']); n = max(1, math.ceil(abs($end - w0) / 0.026))
print(*[f'{w0 + ($end - w0) * k / n:.9f}' for k in range(1, n + 1)])"); do
      out="$OUT/edge/A${A}_$w.json"
      "$OUT/bin/tune.sh" "$out" "$A" "$w" "$prev" 5 0.15 --tol=1e-4 --agree=1e-2
      [ -f "$out" ] || { echo "no value at A $A w $w"; break; }
      prev=$out
    done
  done
done
