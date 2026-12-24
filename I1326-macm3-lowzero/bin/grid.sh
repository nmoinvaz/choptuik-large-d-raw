#!/bin/bash
# usage: grid.sh DIR M RHO PROCS SA SW [extra options]: tune DIR/list.txt from DIR/seed_grid.jsonl into DIR/grid.jsonl
. "$HOME/Source/out-1326x3/bin/env.sh"
D=$1 M=$2 rho=$3 procs=$4 sa=$5 sw=$6
shift 6
touch "$D/grid.jsonl"
caffeinate -is "$PY" -u "$OUT/bin/limited.py" points --grid="$D/seed_grid.jsonl" --grid="$D/grid.jsonl" \
  --list="$D/list.txt" --out="$D/grid.jsonl" --dir="$D/pts" --procs="$procs" --sa="$sa" --sw="$sw" --M="$M" \
  --rho="$rho" --h_lin=1e30 --prec=128 --num_tol=1e-22 --num_n=20 "$@" >> "$D/grid.out" 2>&1
echo "$(date -u '+%F %T') rc $? grid $D" >> "$OUT/grid_steps.log"
