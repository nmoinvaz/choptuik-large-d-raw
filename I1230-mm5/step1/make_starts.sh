#!/bin/bash
# #1230 step 1: carry each ladder state's p, m, c from its last node x_l to x_J = sqrt(1/2) with #1129's join_start.py
# (worktree 7ef20bd5, the one-node-capable kernel's site), one state at a time. A state with held harmonics (the script
# refuses them) goes through join_start_held.py, the same file with that guard turned into a notice.
#   bash make_starts.sh OUTDIR D1 D2 ...        (states from SRC; default the scratch copy of I1098-mac-a/ladder_records)
set -uo pipefail
OUT=$1; shift
SRC=${SRC:-/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/96af23f0-8bc6-4d46-89e9-788d95b17db4/scratchpad/i1098}
SITE=${SITE:-$HOME/Source/site_i1129_n1}
W=$HOME/Source/choptuik-1129/hp
HERE=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$OUT"
for D in "$@"; do
  echo "== D $D $(date -u '+%H:%M:%S') UTC"
  JS="$W/join_start.py"
  "$HOME/venv-i1157/bin/python" -I - "$SRC/D$D.npz" <<'PY'
import json, sys
import numpy as np
m = json.loads(str(np.load(sys.argv[1])["meta"]))
sys.exit(0 if m.get("held") else 1)
PY
  held=$?
  # 0 held, 1 not held, anything else: the check itself failed, so stop (a failed check must not read as "not held")
  [ $held -le 1 ] || { echo "held check failed (rc $held) for D $D"; exit 3; }
  [ $held -eq 0 ] && JS="$HERE/join_start_held.py"
  PYTHONPATH="$SITE:$W" nice -n 10 "$HOME/venv-i1157/bin/python" -u "$JS" "$SRC/D$D.npz" --xJ=0.7071067811865476 \
    --kc=40 --ks=40 --threads=2 --out="$OUT/D${D}_zJ.npz" > "$OUT/D${D}_join.log" 2>&1
  echo "   rc $? ($(basename "$JS")) $(grep -h 'step doubling' "$OUT/D${D}_join.log" | cut -c1-160)"
done
