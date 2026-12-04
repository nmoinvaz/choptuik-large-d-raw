#!/usr/bin/env bash
# run_cvs.sh TREE OUT TAG [PLANT]: chain_vs_series.py of TREE's hp/ on T138-win2/chain, stdout to OUT/TAG.txt, with its start,
# end and exit code. PLANT is the --plant value (omitted: none).
set -u
TREE=$1; OUT=$2; TAG=$3; PLANT=${4:-}
RAW=$HOME/Source/i1165chain-raw
PY=$HOME/Source/choptuik-large-d/.venv/bin/python
mkdir -p "$OUT"
[ -e "$OUT/$TAG.txt" ] && { echo "$OUT/$TAG.txt exists" >&2; exit 2; }
date -u '+%Y-%m-%d %H:%M:%S' > "$OUT/$TAG.start"
git -C "$TREE" rev-parse HEAD > "$OUT/$TAG.commit"
cd "$TREE/hp" || exit 2
args=(--folders=T138-win2/chain)
[ -n "$PLANT" ] && args+=("--plant=$PLANT")
nice -n 10 "$PY" chain_vs_series.py "$RAW" "${args[@]}" > "$OUT/$TAG.txt" 2> "$OUT/$TAG.err"
echo $? > "$OUT/$TAG.rc"
date -u '+%Y-%m-%d %H:%M:%S' > "$OUT/$TAG.end"
