#!/bin/bash
# usage: r012.sh M DIR...: repeat DIR/zero_r0.15.json's zero at radius 0.12
. "$HOME/Source/out-1326x3/bin/env.sh"
M=$1; shift
for d in "$@"; do
  p=$("$PY" -I -c "import json,sys; print(','.join(json.load(open(sys.argv[1]))['zero']))" "$d/zero_r0.15.json")
  "$OUT/bin/zero.sh" "$M" 0.12 "$d/zero_r0.12.json" "$p" --max_iters=4
done
